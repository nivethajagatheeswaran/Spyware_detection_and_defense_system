# collectors/clipboard_monitor.py

import time

class ClipboardMonitor:
    def __init__(self):
        self.last_check = time.time()
        self.access_count = 0

    def collect(self):
        """
        Collect clipboard usage metadata.
        NOTE: No clipboard content is read.
        """
        current_time = time.time()
        interval = current_time - self.last_check
        self.last_check = current_time

        # Placeholder for OS-level hooks later
        # For now, simulate minimal observable behavior
        access_rate = self.access_count / interval if interval > 0 else 0

        return {
            "clipboard_access_count": self.access_count,
            "clipboard_access_rate": round(access_rate, 2),
            "interval": round(interval, 2),
            "sensitive_patterns_detected": False
        }