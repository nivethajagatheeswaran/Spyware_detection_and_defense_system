# defense/executor.py

from defense.actions import DefenseActions

class DefenseExecutor:
    """
    Executes defense actions based on response decisions
    """

    def __init__(self):
        self.actions = DefenseActions()

    def execute(self, decision: str, data: dict) -> list:
        results = []

        if decision == "RESTRICT_NETWORK":
            network_data = data.get("network", {})
            pid = network_data.get("pid")
            if pid:
                results.append(self.actions.restrict_network(pid))

        elif decision == "QUARANTINE_PENDING_USER_APPROVAL":
            processes = data.get("processes", [])
            for proc in processes[:3]:
                pid = proc.get("pid")
                if pid:
                    results.append(self.actions.suspend_process(pid))

        else:
            results.append(f"No executor action for decision: {decision}")

        return results