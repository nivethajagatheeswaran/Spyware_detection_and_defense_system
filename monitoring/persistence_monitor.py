import os
import platform

class PersistenceMonitor:
    def __init__(self):
        self.entries = []

    def collect(self):
        entries = []

        if platform.system() == "Windows":
            startup = os.path.expandvars(
                r"%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup"
            )
            if os.path.exists(startup):
                for item in os.listdir(startup):
                    entries.append(item)

        self.entries = entries

    def get_entries(self):
        return self.entries