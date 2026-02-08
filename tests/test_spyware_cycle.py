from spyware_module.main import SpywareModule

spyware = SpywareModule()

print("=== Running Spyware Module Test Cycle ===")
result = spyware.run_cycle(debug=True)

print("Cycle result:")
print(result)