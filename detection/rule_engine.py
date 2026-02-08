# detection/rule_engine.py

class RuleEngine:
    def evaluate(self, data: dict) -> list:
        alerts = []

        processes = data.get("processes", [])
        network = data.get("network", [])
        persistence = data.get("persistence", [])

        if len(processes) > 200:
            alerts.append("Abnormal number of processes running")

        if len(network) > 50:
            alerts.append("High number of outbound connections")

        if len(persistence) > 10:
            alerts.append("Excessive startup entries detected")

        return alerts