#!/bin/bash

python data_generation/generate.py \
  --hartenfeller_file data/hartenfeller_reaction_set.csv \
  --uspto_files data/uspto_mit_mixed_test_ds.csv data/uspto_mit_mixed_val_ds.csv data/uspto_mit_mixed_train_ds.csv \
  --output_file data/generated_data/hartenfeller_analogical_probe_finetune_ds.csv \
  --filter_names "1,2,4-triazole_acetohydrazide" \
  --max_attempts 5000 \
  --target_count 1500 \
  --split_mode both \
  --train_ratio 0.66

python data_generation/generate.py \
  --hartenfeller_file data/hartenfeller_reaction_set.csv \
  --uspto_files data/uspto_mit_mixed_test_ds.csv data/uspto_mit_mixed_val_ds.csv data/uspto_mit_mixed_train_ds.csv \
  --output_file data/generated_data/hartenfeller_analogical_probe_test_ds.csv \
  --filter_names "1,2,4-triazole_carboxylic-acid/ester" \
  --max_attempts 2000 \
  --target_count 500
