# features/feature_extractor.py

class FeatureExtractor:
    """
    Converts raw monitoring data into a stable ML feature vector
    """

    def extract(self, raw_data: dict, alerts: list = None) -> list:
        alerts = alerts or []

        keyboard = raw_data.get("keyboard", {})
        clipboard = raw_data.get("clipboard", {})
        network = raw_data.get("network", {})

        # Defensive defaults
        keyboard_rate = keyboard.get("keyboard_event_rate", 0)
        clipboard_access = clipboard.get("clipboard_access_count", 0)
        upload_download_ratio = network.get("upload_download_ratio", 0)
        alert_count = len(alerts)

        # Normalization / bounding
        keyboard_rate = min(keyboard_rate / 100.0, 1.0)
        clipboard_access = min(clipboard_access / 50.0, 1.0)
        upload_download_ratio = min(upload_download_ratio / 10.0, 1.0)
        alert_count = min(alert_count / 10.0, 1.0)

        # IMPORTANT: Feature order must NEVER change after training
        return [
            keyboard_rate,            # Feature 0
            clipboard_access,          # Feature 1
            upload_download_ratio,     # Feature 2
            alert_count                # Feature 3
        ]