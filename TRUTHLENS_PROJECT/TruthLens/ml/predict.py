import os
import joblib
import numpy as np
from .preprocessing import clean_text

class Predictor:
    def __init__(self, claim_model_path, claim_vec_path, article_model_path, article_vec_path):
        self.claim_model = None
        self.claim_vec = None
        self.article_model = None
        self.article_vec = None

        if os.path.exists(claim_model_path) and os.path.exists(claim_vec_path):
            self.claim_model = joblib.load(claim_model_path)
            self.claim_vec = joblib.load(claim_vec_path)

        if os.path.exists(article_model_path) and os.path.exists(article_vec_path):
            self.article_model = joblib.load(article_model_path)
            self.article_vec = joblib.load(article_vec_path)

    def _softmax2_to_three(self, p_fake):
        """
        Convert fake probability into (fake, real, uncertain)
        uncertain higher near 0.5
        """
        p_fake = float(p_fake)
        p_real = 1.0 - p_fake
        # uncertain peaks at 0.5
        uncertain = 1.0 - abs(p_fake - 0.5) * 2.0
        uncertain = max(0.0, min(1.0, uncertain))
        # normalize into 3
        total = p_fake + p_real + uncertain
        return p_fake/total, p_real/total, uncertain/total

    def predict(self, text: str, input_type: str):
        text = clean_text(text)

        # fallback rule (agar model missing ho)
        if len(text) < 30:
            return {
                "label": "Uncertain",
                "confidence": 0.51,
                "fake_pct": 0.33,
                "real_pct": 0.33,
                "uncertain_pct": 0.34,
                "model_used": "fallback"
            }

        model = None
        vec = None
        model_used = "fallback"

        if input_type == "claim" and self.claim_model and self.claim_vec:
            model, vec = self.claim_model, self.claim_vec
            model_used = "claim_model"
        elif input_type == "article" and self.article_model and self.article_vec:
            model, vec = self.article_model, self.article_vec
            model_used = "article_model"

        if not model or not vec:
            # heuristic fallback
            suspicious = any(k in text.lower() for k in ["shocking", "breaking", "100%", "guaranteed", "click here", "miracle"])
            if suspicious:
                return {"label":"Fake","confidence":0.62,"fake_pct":0.62,"real_pct":0.24,"uncertain_pct":0.14,"model_used":"fallback"}
            return {"label":"Real","confidence":0.60,"fake_pct":0.25,"real_pct":0.60,"uncertain_pct":0.15,"model_used":"fallback"}

        X = vec.transform([text])

        # Probability if available
        if hasattr(model, "predict_proba"):
            proba = model.predict_proba(X)[0]
            # assume binary: class1 = fake
            if len(proba) == 2:
                p_fake = float(proba[1])
            else:
                # if already multi-class
                p_fake = float(max(proba))
            fake, real, uncertain = self._softmax2_to_three(p_fake)

            label = "Fake" if fake > real and fake > uncertain else ("Real" if real > fake and real > uncertain else "Uncertain")
            confidence = float(max(fake, real, uncertain))

            return {
                "label": label,
                "confidence": round(confidence, 4),
                "fake_pct": round(fake, 4),
                "real_pct": round(real, 4),
                "uncertain_pct": round(uncertain, 4),
                "model_used": model_used
            }

        # if no proba
        pred = model.predict(X)[0]
        label = "Fake" if str(pred).lower() in ["1","fake","false"] else "Real"
        return {"label":label,"confidence":0.60,"fake_pct":0.55,"real_pct":0.35,"uncertain_pct":0.10,"model_used":model_used}