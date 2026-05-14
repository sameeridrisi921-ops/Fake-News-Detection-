import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "truthlens-secret-key-123")
    DB_PATH = os.path.join(BASE_DIR, "truthlens.db")

    ARTIFACTS_DIR = os.path.join(BASE_DIR, "artifacts")
    CLAIM_MODEL_PATH = os.path.join(ARTIFACTS_DIR, "claim_model.joblib")
    CLAIM_VECTORIZER_PATH = os.path.join(ARTIFACTS_DIR, "claim_vectorizer.joblib")

    ARTICLE_MODEL_PATH = os.path.join(ARTIFACTS_DIR, "article_model.joblib")
    ARTICLE_VECTORIZER_PATH = os.path.join(ARTIFACTS_DIR, "article_vectorizer.joblib")