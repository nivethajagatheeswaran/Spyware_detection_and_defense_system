# mitre_mapping/spyware_attack_map.py

MITRE_SPYWARE_MAP = {
    "Abnormal keyboard monitoring rate": {
        "technique_id": "T1056",
        "technique_name": "Input Capture",
        "tactic": "Collection",
        "description": "Process exhibits behavior consistent with keyboard input monitoring."
    },
    "Excessive clipboard polling": {
        "technique_id": "T1115",
        "technique_name": "Clipboard Data",
        "tactic": "Collection",
        "description": "Frequent clipboard access indicative of data harvesting."
    },
    "Suspicious outbound data exfiltration": {
        "technique_id": "T1041",
        "technique_name": "Exfiltration Over C2 Channel",
        "tactic": "Exfiltration",
        "description": "High outbound data transfer with minimal inbound traffic."
    }
}