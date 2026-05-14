"""Lightweight Explainability for TF-IDF Models

Goal:
- Show top positive and negative terms for a given prediction.
- This is educational explainability for report/viva.

Works with linear models like LogisticRegression or LinearSVC.
"""

import numpy as np

def top_terms(model, vectorizer, text: str, k: int = 10):
    if model is None or vectorizer is None:
        return {"pos": [], "neg": []}

    if not hasattr(model, "coef_"):
        return {"pos": [], "neg": []}

    X = vectorizer.transform([text])
    coef = model.coef_[0]
    # feature contribution approx: tfidf * weight
    contrib = (X.toarray()[0] * coef)
    idx = np.argsort(contrib)

    feats = vectorizer.get_feature_names_out()

    neg_idx = idx[:k]
    pos_idx = idx[-k:][::-1]

    neg = [(feats[i], float(contrib[i])) for i in neg_idx if contrib[i] != 0]
    pos = [(feats[i], float(contrib[i])) for i in pos_idx if contrib[i] != 0]
    return {"pos": pos, "neg": neg}
