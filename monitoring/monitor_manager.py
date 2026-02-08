from .process_monitor import ProcessMonitor
from .network_monitor import NetworkMonitor
from .persistence_monitor import PersistenceMonitor

class MonitorManager:
    def __init__(self):
        self.process_monitor = ProcessMonitor()
        self.network_monitor = NetworkMonitor()
        self.persistence_monitor = PersistenceMonitor()

    def collect_all(self):
        self.process_monitor.collect()
        self.network_monitor.collect()
        self.persistence_monitor.collect()

    def get_all_data(self):
        return {
            "processes": self.process_monitor.get_snapshot(),
            "network": self.network_monitor.get_connections(),
            "persistence": self.persistence_monitor.get_entries()
        }