#!/bin/bash

python chemformer/molbart/predict.py \
    vocabulary_path=chemformer/bart_vocab_downstream.json \
    data_path=data/annotated_reaction_data/hartenfeller_test_ds_reannotated.csv \
    model_path=chemformer/model/last.ckpt \
    task=forward_prediction \
    output_sampled_smiles=predictions/predicted_product.csv \
    batch_size=1
