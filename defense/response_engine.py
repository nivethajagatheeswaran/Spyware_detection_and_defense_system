# defense/response_engine.py

from defense.network_blocker import NetworkBlocker
from defense.quarantine_manager import QuarantineManager
from logging.forensic_logger import ForensicLogger
import yaml

class ResponseEngine:
    """
    Decision + response coordination engine
    """

    def __init__(self):
        with open("config/thresholds.yaml") as f:
            self.thresholds = yaml.safe_load(f)["spyware"]

        self.network_blocker = NetworkBlocker()
        self.quarantine_manager = QuarantineManager()
        self.forensic_logger = ForensicLogger()

    def decide(self, risk_score: float, alerts: list) -> str:
        if risk_score >= self.thresholds.get("critical_risk", 1.0):
            return "IMMEDIATE_QUARANTINE"

        if risk_score >= self.thresholds["high_risk"]:
            return "QUARANTINE_PENDING_USER_APPROVAL"

        if risk_score >= self.thresholds["medium_risk"]:
            return "RESTRICT_NETWORK"

        if risk_score >= self.thresholds["low_risk"]:
            return "LOG_AND_MONITOR"

        return "NO_ACTION"

    def act(self, decision: str, context: dict) -> list:
        results = []
        self.forensic_logger.capture(context)

        if decision == "RESTRICT_NETWORK":
            results.append(self.network_blocker.restrict())

        elif decision in ("QUARANTINE_PENDING_USER_APPROVAL", "IMMEDIATE_QUARANTINE"):
            results.append(self.quarantine_manager.prepare(context))

        return results