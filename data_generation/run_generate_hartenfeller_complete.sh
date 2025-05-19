#!/bin/bash

python data_generation/generate.py \
  --hartenfeller_file data/hartenfeller_reaction_set.csv \
  --uspto_files data/uspto_mit_mixed_test_ds.csv data/uspto_mit_mixed_val_ds.csv data/uspto_mit_mixed_train_ds.csv \
  --output_file data/generated_data/hartenfeller_test_ds.csv \
  --split_mode test
