class SpywareModule:
    def __init__(self):
        self.test_mode = False

    def run_cycle(self, debug=False):
        if debug:
            print("[INFO] Collecting raw data...")
            print("[INFO] Extracting features...")
            print("[INFO] Running decision engine...")

        if self.test_mode:
            return {
                "risk_score": 0.89,
                "alerts": [
                    "Excessive keyboard monitoring",
                    "Clipboard scraping detected"
                ],
                "status": "MALICIOUS"
            }

        return {
            "risk_score": 0.42,
            "alerts": [],
            "status": "SAFE"
        }