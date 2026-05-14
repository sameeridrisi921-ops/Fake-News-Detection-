"""Run full training pipeline

1) (Optional) Put big datasets into:
   TruthLens/data/raw/*.csv
   or use:
   data/raw/liar/*.tsv
   data/raw/welfake/*.csv

2) Build datasets:
   python -m TruthLens.ml.build_liar
   python -m TruthLens.ml.build_welfake
   (or) python -m TruthLens.ml.build_dataset

3) Train models:
   python -m TruthLens.ml.train_article
   python -m TruthLens.ml.train_claim

Artifacts produced:
   TruthLens/artifacts/article_model.joblib
   TruthLens/artifacts/article_vectorizer.joblib
   TruthLens/artifacts/claim_model.joblib
   TruthLens/artifacts/claim_vectorizer.joblib
"""
