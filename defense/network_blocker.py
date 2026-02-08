# defense/network_blocker.py

import subprocess
import platform

class NetworkBlocker:
    """
    OS-level network containment
    """

    def restrict(self) -> str:
        if platform.system() != "Windows":
            return "Network restriction not supported on this OS"

        try:
            subprocess.run(
                [
                    "netsh",
                    "advfirewall",
                    "set",
                    "allprofiles",
                    "firewallpolicy",
                    "blockinbound,allowoutbound"
                ],
                capture_output=True,
                check=True
            )
            return "Network access restricted via firewall"
        except subprocess.CalledProcessError as e:
            return f"Firewall command failed: {e}"