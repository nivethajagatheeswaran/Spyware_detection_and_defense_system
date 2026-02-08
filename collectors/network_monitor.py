# collectors/network_monitor.py

import psutil
import time

class NetworkMonitor:
    def __init__(self):
        self.last_stats = psutil.net_io_counters()
        self.last_time = time.time()

    def collect(self):
        current_stats = psutil.net_io_counters()
        current_time = time.time()

        interval = max(current_time - self.last_time, 1)

        bytes_sent = current_stats.bytes_sent - self.last_stats.bytes_sent
        bytes_recv = current_stats.bytes_recv - self.last_stats.bytes_recv

        upload_rate = bytes_sent / interval
        download_rate = bytes_recv / interval

        ratio = (
            upload_rate / download_rate
            if download_rate > 0 else upload_rate
        )

        self.last_stats = current_stats
        self.last_time = current_time

        return {
            "upload_rate": round(upload_rate, 2),
            "download_rate": round(download_rate, 2),
            "upload_download_ratio": round(ratio, 2),
            "interval": round(interval, 2),
            "timestamp": round(current_time, 2)
        }