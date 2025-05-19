#!/bin/bash

python chemformer/molbart/fine_tune.py \
    vocabulary_path=chemformer/bart_vocab_downstream.json \
    data_path=data/generated_data/hartenfeller_analogical_probe_finetune_ds.csv \
    model_path=chemformer/model/last.ckpt \
    task=forward_prediction \
    batch_size=64 \
    n_epochs=20 \
    learning_rate=0.001 \
    schedule="cycle" \
    augmentation_probability=0.5