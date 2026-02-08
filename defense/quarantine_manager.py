# defense/quarantine_manager.py

import os
import json
from datetime import datetime

class QuarantineManager:
    """
    Prepares forensic evidence for quarantine review
    """

    def __init__(self, base_dir="quarantine"):
        self.base_dir = base_dir

    def prepare(self, context: dict) -> str:
        os.makedirs(self.base_dir, exist_ok=True)

        timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
        evidence_path = os.path.join(
            self.base_dir, f"spyware_case_{timestamp}.json"
        )

        with open(evidence_path, "w") as f:
            json.dump(context, f, indent=2)

        return f"Quarantine evidence prepared at {evidence_path}"