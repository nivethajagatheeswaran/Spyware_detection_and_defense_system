MITRE_MAP = {
    "Excessive startup entries detected": {
        "technique": "T1547",
        "name": "Boot or Logon Autostart Execution"
    },
    "High number of outbound connections": {
        "technique": "T1071",
        "name": "Application Layer Protocol"
    },
    "Abnormal number of processes running": {
        "technique": "T1057",
        "name": "Process Discovery"
    }
}

def map_alerts(alerts):
    mapped = []
    for alert in alerts:
        if alert in MITRE_MAP:
            mapped.append({
                "alert": alert,
                "mitre": MITRE_MAP[alert]
            })
    return mapped