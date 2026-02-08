import psutil

class ProcessMonitor:
    def __init__(self):
        self.process_snapshot = []

    def collect(self):
        snapshot = []
        for proc in psutil.process_iter(attrs=[
            'pid', 'name', 'username', 'cpu_percent', 'memory_percent'
        ]):
            try:
                snapshot.append(proc.info)
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                continue

        self.process_snapshot = snapshot

    def get_snapshot(self):
        return self.process_snapshot