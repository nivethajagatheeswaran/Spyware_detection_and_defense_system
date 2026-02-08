# detection/ml_detector.py

import joblib
import os

class MLDetector:
    """
    ML-based anomaly + classification scoring
    """

    def __init__(self):
        base = os.path.abspath(os.path.dirname(__file__))
        models_dir = os.path.join(base, "..", "models")

        try:
            self.iforest = joblib.load(
                os.path.join(models_dir, "isolation_forest.pkl")
            )
            self.rf = joblib.load(
                os.path.join(models_dir, "random_forest.pkl")
            )
        except Exception:
            self.iforest = None
            self.rf = None

    def predict(self, features: list) -> float:
        """
        Returns ML-based risk adjustment (0.0 – 0.4)
        """
        if not self.iforest or not self.rf:
            return 0.0

        score = 0.0

        anomaly = self.iforest.predict([features])[0]
        rf_prob = self.rf.predict_proba([features])[0][1]

        if anomaly == -1:
            score += 0.15

        score += rf_prob * 0.25

        return round(min(score, 0.4), 2)