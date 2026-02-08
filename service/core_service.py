# service/core_service.py

from spyware_module.engine.spyware_engine import SpywareModule
import time
import logging

class SpywareService:
    """
    Core service logic for running the spyware detection cycle.
    Can be imported without triggering Windows service code.
    """
    def __init__(self, interval=5):
        self.interval = interval
        self.running = True
        self.spyware = SpywareModule()

    def stop(self):
        self.running = False

    def run(self):
        logging.info("SpywareService started")
        while self.running:
            try:
                self.spyware.run_cycle()
            except Exception as e:
                logging.error(f"SpywareService error: {e}")
            time.sleep(self.interval)
        logging.info("SpywareService stopped")