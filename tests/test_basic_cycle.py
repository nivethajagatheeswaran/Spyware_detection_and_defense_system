# spyware_module/tests/test_basic_cycle.py

import sys
import os

# Add project root to path
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, PROJECT_ROOT)

from spyware_module.engine.spyware_engine import SpywareModule

print("=== Spyware Module: Basic Test ===")

spyware = SpywareModule()

result = spyware.run_cycle(debug=True)

print("\n=== FINAL RESULT ===")
print(result)