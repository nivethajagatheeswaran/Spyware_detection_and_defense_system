import psutil

class NetworkMonitor:
    def __init__(self):
        self.connections = []

    def collect(self):
        conns = []
        for conn in psutil.net_connections(kind='inet'):
            conns.append({
                "pid": conn.pid,
                "laddr": str(conn.laddr),
                "raddr": str(conn.raddr) if conn.raddr else None,
                "status": conn.status
            })
        self.connections = conns

    def get_connections(self):
        return self.connections