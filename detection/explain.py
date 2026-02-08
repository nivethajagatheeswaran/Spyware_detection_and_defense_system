# detection/explain.py

def explain_decision(risk_score, decision, mitre_data):
    if risk_score >= 0.75:
        severity = "High"
    elif risk_score >= 0.5:
        severity = "Medium"
    elif risk_score >= 0.2:
        severity = "Low"
    else:
        severity = "Informational"

    return {
        "risk_score": risk_score,
        "severity": severity,
        "decision": decision,
        "mitre_mapping": mitre_data,
        "summary": (
            f"{severity} risk detected. "
            f"Decision '{decision}' applied based on behavioral analysis."
        )
    }