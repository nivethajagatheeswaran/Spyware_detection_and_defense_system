# mitre_mapping/mapper.py

from mitre_mapping.spyware_attack_map import MITRE_SPYWARE_MAP

class MitreMapper:
    def map_alerts(self, alerts):
        mappings = []

        for alert in alerts:
            if alert in MITRE_SPYWARE_MAP:
                mappings.append(MITRE_SPYWARE_MAP[alert])

        return mappings