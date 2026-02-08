from spyware_module.engine.spyware_engine import SpywareModule

print("=== TEST 3: Suspicious Spyware Simulation ===")

engine = SpywareModule()
engine.test_mode = True

result = engine.run_cycle(debug=True)

print("\nResult:")
print(result)