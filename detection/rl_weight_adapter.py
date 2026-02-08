# detection/rl_weight_adapter.py

class RLWeightAdapter:
    """
    Lightweight reinforcement tuning for feature weights
    """

    def __init__(self, initial_weights: dict):
        self.weights = initial_weights.copy()
        self.learning_rate = 0.05

    def update(self, feedback: int, features: dict):
        """
        feedback: +1 (true spyware), -1 (false positive)
        features: dict of feature contributions
        """
        for feature, value in features.items():
            if feature in self.weights:
                self.weights[feature] += self.learning_rate * feedback * value
                self.weights[feature] = max(self.weights[feature], 0.01)

        self._normalize()

    def _normalize(self):
        total = sum(self.weights.values())
        if total == 0:
            return

        for key in self.weights:
            self.weights[key] /= total

    def get_weights(self):
        return self.weights.copy()