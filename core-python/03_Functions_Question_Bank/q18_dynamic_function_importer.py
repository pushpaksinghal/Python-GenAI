# Problem 18: Dynamic Function Importer
# Use importlib to load and call functions dynamically.

import importlib

def dynamic_call(func_path, *args):
    module_name, func_name = func_path.rsplit(".", 1)
    module = importlib.import_module(module_name)
    func = getattr(module, func_name)
    return func(*args)

print(dynamic_call("math.sqrt", 16))  # Expected: 4.0
