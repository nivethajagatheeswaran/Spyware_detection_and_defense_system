# defense/actions.py

import psutil

class DefenseActions:
    """
    Low-level process and network response actions
    """

    def restrict_network(self, pid: int) -> str:
        """
        Placeholder for per-process network restriction
        """
        if not pid:
            return "Invalid PID for network restriction"
        return f"Network restriction scheduled for PID {pid}"

    def suspend_process(self, pid: int) -> str:
        try:
            proc = psutil.Process(pid)
            proc.suspend()
            return f"Process {pid} suspended"
        except psutil.NoSuchProcess:
            return f"PID {pid} does not exist"
        except psutil.AccessDenied:
            return f"Access denied while suspending PID {pid}"
        except Exception as e:
            return f"Failed to suspend PID {pid}: {e}"

    def terminate_process(self, pid: int) -> str:
        try:
            proc = psutil.Process(pid)
            proc.terminate()
            return f"Process {pid} terminated"
        except psutil.NoSuchProcess:
            return f"PID {pid} does not exist"
        except psutil.AccessDenied:
            return f"Access denied while terminating PID {pid}"
        except Exception as e:
            return f"Failed to terminate PID {pid}: {e}"