# Rethinking NLP for Chemistry
## A Critical Look at the USPTO Benchmark
This repository supports the experiments described in our ARR 2025 May Cycle paper.

### Motivation
Recent NLP-inspired models have achieved high accuracy on benchmark chemical synthesis datasets like USPTO-MIT [1], but these scores often do not reflect true generalization to real-world chemistry. This repository presents the code that helps us to reproduce all prediction and fine-tuning experiments in the paper.

**Important note:** This repository includes selected and slightly modified components from the original [Chemformer](https://github.com/MolecularAI/Chemformer) repository [2]. We adapted only the code relevant to our study on benchmark generalization. Full credit for the original model architecture and implementation belongs to the original authors.

---

### Frequency-Driven Bias Experiments

We use [Chemformer](https://github.com/MolecularAI/Chemformer), a state-of-the-art BART [3] model, to probe the generalization capabilities of models trained on USPTO-based datasets and highlight limitations of this benchmark. We show that Chemformer’s predictive accuracy is strongly correlated with the frequency of reaction types in the USPTO-MIT training set. To reproduce this:

- Execute `chemformer/molbart/run_predict.sh` from the root repository to run Chemformer (trained on USPTO) on our annotated Hartenfeller [4] dataset.
- Reaction types are assigned using [Rxn-INSIGHT](https://github.com/mrodobbe/Rxn-INSIGHT) [5] and mapped to USPTO frequencies using the code available in `annotate_reactions/annotate.py`.

These results correspond to **Table 2** and **Section 3.2.3** in the paper.

### Analogical Generalization Experiment

We test whether Chemformer can generalize from one reaction to a mechanistically related one to demonstrate what is missing from the current benchmark and how can it be completed through diversity and similar reaction mechanisms.

- **Reaction A**: 1,2,4-triazole_acetohydrazide (used for fine-tuning)
- **Reaction B**: 1,2,4-triazole_carboxylic-acid/ester (evaluated in zero-shot)

Steps:
1. Generate data for Reaction A and B by executing `data_generation/run_generate_analogical_probe.sh` from the root repository.
2. Fine-tune the Chemformer model on 1,000 samples of Reaction A.
2. Evaluate performance on Reaction B using Chemformer.
3. Compare Top-1, Top-5, and Top-10 accuracy before and after fine-tuning.

These results correspond to **Table 3** and **Section 3.2.3** in the paper.

---

### Setup & Usage

All data required to reproduce the experiments is available in this repository under the `data` directory.

The model weights should be downloaded from the link proposed in the original [Chemformer repository](https://github.com/MolecularAI/Chemformer), specifically from `models > fine-tuned > uspto_mixed`, and placed in a new `model` directory inside the `chemformer` folder.

This project requires two separate `conda` environments. To set up the `chemformer` environment, follow the instructions provided in the original [Chemformer repository](https://github.com/MolecularAI/Chemformer)

To run the rest of the code, follow the steps below to create a new conda environment. Python 
```bash
# Set up conda environment
conda create -c conda-forge -n chem-env python=3.10 rdkit

# Activate environment
conda activate chem-env

# These two installations should be sufficient to run the code:
pip install rxn_insight
pip install tqdm
```
---

### Results Summary

| Experiment | Top-1 Accuracy | Top-10 Accuracy |
|------------|----------------|-----------------|
| USPTO-MIT Test Set | 90.9% | 94.1% |
| Hartenfeller (All) | 15.0% | 18.1% |
| Rare Reactions (<10 seen in USPTO) | 1.1% | 1.75% |
| Reaction B (zero-shot) | 0.0% | 0.0% |
| Reaction B (after fine-tuning on A) | 18.8% | 38.0% |

See **Figure 3** and **Table 2/3** in the paper.

---

### References
[1] Jin, W., Coley, C., Barzilay, R., & Jaakkola, T. (2017). Predicting organic reaction outcomes with weisfeiler-lehman network. Advances in neural information processing systems, 30.

[2] Irwin, R., Dimitriadis, S., He, J., & Bjerrum, E. J. (2022). Chemformer: A pre-trained transformer for computational chemistry. Machine Learning: Science and Technology, 3(1), 015022.

[3] Lewis, M., Liu, Y., Goyal, N., Ghazvininejad, M., Mohamed, A., Levy, O., ... & Zettlemoyer, L. (2019). Bart: Denoising sequence-to-sequence pre-training for natural language generation, translation, and comprehension. arXiv preprint arXiv:1910.13461.

[4] Hartenfeller, M., Eberle, M., Meier, P., et al. (2011). A collection of robust organic synthesis reactions for in silico molecule design. Journal of Chemical Information and Modeling, 51(12), 3093–3098.

[5] Dobbelaere, M. R., Lengyel, I., Stevens, C. V., & Van Geem, K. M. (2024). Rxn-INSIGHT: Fast chemical reaction analysis using bond-electron matrices. Journal of Cheminformatics, 16(1), 37.
