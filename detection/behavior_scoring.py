# detection/behavior_scoring.py

from detection.ml_detector import MLDetector
from features.feature_extractor import FeatureExtractor

class BehaviorScorer:
    """
    Combines heuristic scoring + ML-based adjustment
    Returns a normalized risk score (0.0 – 1.0)
    """

    def __init__(self):
        self.ml = MLDetector()
        self.extractor = FeatureExtractor()

    def calculate(self, data: dict, alerts: list) -> float:
        score = 0.0

        processes = data.get("processes", [])
        network = data.get("network", [])
        persistence = data.get("persistence", [])

        # Heuristic signals
        score += min(len(processes) / 300, 1.0) * 0.30
        score += min(len(network) / 100, 1.0) * 0.40
        score += min(len(persistence) / 20, 1.0) * 0.20

        # Alert amplification
        score += len(alerts) * 0.05

        # ML-based adjustment
        try:
            features = self.extractor.extract(data, alerts)
            score += self.ml.predict(features)
        except Exception:
            # ML failure should never crash detection
            pass

        return round(min(score, 1.0), 2)