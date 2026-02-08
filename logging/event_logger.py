# logging/event_logger.py

import json
from datetime import datetime

class EventLogger:
    def log(self, raw_data, alerts, risk_score, decision, mitre, explanation):
        event = {
            "timestamp": datetime.utcnow().isoformat(),
            "module": "Spyware_Detection",
            "risk_score": risk_score,
            "decision": decision,
            "alerts": alerts,
            "mitre": mitre,
            "explanation": explanation
        }

        with open("siem_events.json", "a") as f:
            f.write(json.dumps(event) + "\n")