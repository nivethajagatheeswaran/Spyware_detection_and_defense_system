# spyware_module/main.py

from spyware_module.engine.spyware_engine import SpywareModule

def main():
    """
    Entry point for the Spyware Detection & Defense Module
    Runs as a continuous background service
    """
    service = SpywareService(interval=10)
    service.run()


if __name__ == "__main__":
    spyware = SpywareModule()
    result = spyware.run_cycle(debug=True)
    print(result)