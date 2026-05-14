import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, accuracy_score
from .preprocessing import normalize_for_ml
from ..config import ARTICLE_MODEL_PATH, ARTICLE_VECT_PATH

def train_article(csv_path: str = "TruthLens/data/article_dataset.csv"):
    df = pd.read_csv(csv_path)
    df["text"] = df["text"].astype(str).map(normalize_for_ml)
    df["label"] = df["label"].astype(str).str.lower().map(
        lambda x: "real" if x in ["1","real","true"] else ("fake" if x in ["0","fake","false"] else x)
    )

    df = df[df["label"].isin(["real","fake"])].copy()

    X_train, X_test, y_train, y_test = train_test_split(
        df["text"], df["label"], test_size=0.2, random_state=42, stratify=df["label"]
    )

    vec = TfidfVectorizer(ngram_range=(1,2), min_df=2, max_features=90000)
    Xtr = vec.fit_transform(X_train)
    Xte = vec.transform(X_test)

    model = LogisticRegression(max_iter=10000)
    model.fit(Xtr, y_train)

    pred = model.predict(Xte)
    acc = accuracy_score(y_test, pred)
    print("Article model accuracy:", round(acc, 4))
    print(classification_report(y_test, pred))

    joblib.dump(model, ARTICLE_MODEL_PATH)
    joblib.dump(vec, ARTICLE_VECT_PATH)
    print("Saved:", ARTICLE_MODEL_PATH, ARTICLE_VECT_PATH)

if __name__ == "__main__":
    train_article()
