# service/spyware_service.py

import sys
import os
import time
import win32serviceutil
import win32service
import win32event
import servicemanager

from .core_service import SpywareService  # import the core logic

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
PROJECT_ROOT = os.path.abspath(os.path.join(BASE_DIR, ".."))
sys.path.insert(0, PROJECT_ROOT)


class SpywareDetectionService(win32serviceutil.ServiceFramework):
    _svc_name_ = "SpywareDetectionService"
    _svc_display_name_ = "Spyware Detection & Defense Service"
    _svc_description_ = "Monitors system behavior to detect and mitigate spyware activity."

    def __init__(self, args):
        super().__init__(args)
        self.stop_event = win32event.CreateEvent(None, 0, 0, None)
        self.running = True
        self.interval = 5
        self.spyware_service = SpywareService(interval=self.interval)

    def SvcStop(self):
        self.ReportServiceStatus(win32service.SERVICE_STOP_PENDING)
        self.spyware_service.stop()
        win32event.SetEvent(self.stop_event)
        servicemanager.LogInfoMsg("Spyware Detection Service stopping")

    def SvcDoRun(self):
        servicemanager.LogInfoMsg("Spyware Detection Service started")
        self.spyware_service.run()
        servicemanager.LogInfoMsg("Spyware Detection Service stopped")


if __name__ == "__main__":
    win32serviceutil.HandleCommandLine(SpywareDetectionService)