import argparse
import pandas as pd
import rxn_insight as ri
from tqdm import tqdm


def annotate_reactions(input_csv: str, output_csv: str):
    df = pd.read_csv(input_csv)

    classes = []
    names = []
    reactant_types = []
    product_types = []

    for idx, row in tqdm(df.iterrows(), total=len(df), desc="Annotating reactions"):
        rxn = f"{row['reactants']}>>{row['products']}"
        try:
            rxn_obj = ri.Reaction(rxn)
            info = rxn_obj.get_reaction_info()

            classes.append(info['CLASS'])
            names.append(info['NAME'])
            reactant_types.append(info['FG_REACTANTS'])
            product_types.append(info['FG_PRODUCTS'])

        except Exception:
            classes.append("enantiomers") # Rxn-INSIGHT can't handle enantiomers for the moment
            names.append("enantiomers")
            reactant_types.append("enantiomers")
            product_types.append("enantiomers")

    df["name"] = names
    df["class"] = classes
    df["reactant_type"] = reactant_types
    df["product_type"] = product_types

    df.to_csv(output_csv, index=False)
    print(f"Annotated dataset saved to {output_csv}")


def main():
    parser = argparse.ArgumentParser(description="Annotate reactions with rxn_insight.")
    parser.add_argument("--input_csv", type=str, required=True, help="Path to input CSV file.")
    parser.add_argument("--output_csv", type=str, required=True, help="Path to save the annotated CSV.")

    args = parser.parse_args()
    annotate_reactions(args.input_csv, args.output_csv)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nProcess interrupted by user.")
