# collectors/keyboard_monitor.py

import time

class KeyboardMonitor:
    def __init__(self):
        self.last_check = time.time()
        self.event_count = 0

    def collect(self):
        """
        Collect keyboard activity metadata.
        No key content is captured.
        """
        current_time = time.time()
        interval = current_time - self.last_check
        self.last_check = current_time

        event_rate = self.event_count / interval if interval > 0 else 0

        return {
            "keyboard_event_count": self.event_count,
            "keyboard_event_rate": round(event_rate, 2),
            "interval": round(interval, 2)
        }