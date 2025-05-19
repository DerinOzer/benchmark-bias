import argparse
import pandas as pd
from rdkit import Chem
from rdkit.Chem import AllChem
from rdkit.Chem.rdChemReactions import ReactionFromSmarts
from sklearn.model_selection import train_test_split
import random
from itertools import chain
import os


def sanitize(products):
    sanitized = []
    for mol in products:
        try:
            Chem.SanitizeMol(mol)
            sanitized.append(Chem.MolFromSmiles(Chem.MolToSmiles(mol)))
        except:
            continue
    return [p for p in sanitized if p is not None]


def load_uspto_molecules(file_paths):
    molecules = set()
    for path in file_paths:
        df = pd.read_csv(path)
        for r in df["reactants"].dropna():
            parts = r.split(".")
            for smi in parts:
                smi = smi.strip()
                if smi:
                    molecules.add(smi)
    return list(molecules)


def load_train_sets(train_file):
    df = pd.read_csv(train_file)
    return set(df["reactants"].dropna().unique()), set(df["products"].dropna().unique())


def generate_for_reaction(rxn_row, uspto_mols, max_attempts=1000, target_count=50):
    output = []
    name = rxn_row["name"]
    smirks = rxn_row["smirks"]

    try:
        rxn = ReactionFromSmarts(smirks)
        templates = [rxn.GetReactantTemplate(i) for i in range(rxn.GetNumReactantTemplates())]
        if any(tpl is None for tpl in templates):
            return output
    except:
        print(f"Skipping invalid SMARTS: {smirks}")
        return output

    valid_count, attempts = 0, 0
    while valid_count < target_count and attempts < max_attempts:
        attempts += 1
        try:
            candidates = []
            for tpl in templates:
                mol = None
                while mol is None or not mol.HasSubstructMatch(tpl):
                    mol = Chem.MolFromSmiles(random.choice(uspto_mols))
                candidates.append(mol)

            products = sanitize(chain.from_iterable(rxn.RunReactants(tuple(candidates))))
            if not products:
                continue

            product_smi = Chem.MolToSmiles(products[0])
            reactant_smi = ".".join(Chem.MolToSmiles(m) for m in candidates)

            output.append([reactant_smi, product_smi, name])
            valid_count += 1
        except:
            continue

    return output


def main(args):
    reaction_df = pd.read_csv(args.hartenfeller_file)
    reaction_df.columns = ["name", "smirks", "educt1_smiles", "educt2_smiles"]
    if args.filter_names:
        names = set(args.filter_names)
        reaction_df = reaction_df[reaction_df["name"].isin(names)]

    uspto_mols = load_uspto_molecules(args.uspto_files)

    output_rows = []
    for idx, row in reaction_df.iterrows():
        print(f"Processing {idx}/{len(reaction_df)}: {row['name']}")
        generated = generate_for_reaction(row, uspto_mols, args.max_attempts, args.target_count)
        output_rows.extend(generated)

    output_df = pd.DataFrame(output_rows, columns=["reactants", "products", "name"]).drop_duplicates()

    if args.split_mode == "test":
        output_df["set"] = "test"
    elif args.split_mode == "train":
        output_df["set"] = "train"
    elif args.split_mode == "both":
        train_df, test_df = train_test_split(output_df, train_size=args.train_ratio, random_state=42)
        train_df["set"] = "train"
        test_df["set"] = "test"
        output_df = pd.concat([train_df, test_df], ignore_index=True)

    output_df.to_csv(args.output_file, index=False)
    print(f"Saved {len(output_df)} reactions to {args.output_file}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate Hartenfeller reactions with USPTO reactants.")
    parser.add_argument("--hartenfeller_file", required=True, help="CSV file with Hartenfeller reactions")
    parser.add_argument("--uspto_files", required=True, nargs="+", help="One or more USPTO CSVs with reactants columns")
    parser.add_argument("--output_file", default="generated_hartenfeller.csv", help="Where to save the output CSV")
    parser.add_argument("--filter_names", nargs="+", default=[], help="List of reaction names to filter (optional)")
    parser.add_argument("--split_mode", choices=["train", "test", "both"], default="test",
                        help="Whether to generate only 'train', only 'test', or both (default: test)")
    parser.add_argument("--train_ratio", type=float, default=0.8,
                        help="Train split ratio if split_mode=both (default: 0.8)")
    parser.add_argument("--max_attempts", type=int, default=1000,
                        help="Maximum attempts per reaction (default: 1000)")
    parser.add_argument("--target_count", type=int, default=50,
                        help="Target number of valid products per reaction (default: 50)")

    try:
        args = parser.parse_args()
        main(args)
    except KeyboardInterrupt:
        print("\nProcess interrupted by user.")