# utils/explainer.py

class DetectionExplainer:
    def explain(self, risk_score, alerts, mitre_mappings):
        explanation = []

        explanation.append(f"Overall spyware risk score: {risk_score}")

        if alerts:
            explanation.append("Detected suspicious behaviors:")
            for alert in alerts:
                explanation.append(f" - {alert}")

        if mitre_mappings:
            explanation.append("Mapped MITRE ATT&CK techniques:")
            for m in mitre_mappings:
                explanation.append(
                    f" - {m['technique_id']} ({m['technique_name']}): {m['description']}"
                )

        return explanation