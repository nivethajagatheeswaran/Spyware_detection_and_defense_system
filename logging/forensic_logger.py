# logging/forensic_logger.py

import json
from datetime import datetime

class ForensicLogger:
    def capture(self, context):
        record = {
            "timestamp": datetime.utcnow().isoformat(),
            "context": context
        }

        with open("forensic_log.json", "a") as f:
            f.write(json.dumps(record) + "\n")