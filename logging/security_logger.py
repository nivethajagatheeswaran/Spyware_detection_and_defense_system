import json
import datetime
from pathlib import Path

LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)

class SecurityLogger:
    def __init__(self, module="spyware"):
        self.log_file = LOG_DIR / f"{module}.log"

    def log(self, level, message, context=None):
        entry = {
            "timestamp": datetime.datetime.utcnow().isoformat(),
            "level": level,
            "message": message,
            "context": context or {}
        }
        with open(self.log_file, "a") as f:
            f.write(json.dumps(entry) + "\n")