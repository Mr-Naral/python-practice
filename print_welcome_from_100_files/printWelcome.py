import importlib.util
import os
import sys

sys.dont_write_bytecode = True

current_dir = os.path.dirname(os.path.abspath(__file__))
base_path = os.path.join(current_dir, "..", "CWH - python 100 days of code")

for i in range(1, 101):
    file_path = os.path.join(base_path, f"Day {i}", f"Day{i}.py")

    spec = importlib.util.spec_from_file_location(f"day{i}", file_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    # OPTIONAL cleanup (only if pycache somehow exists)
    pycache_path = os.path.join(base_path, f"Day {i}", "__pycache__")
    if os.path.exists(pycache_path):
        import shutil
        shutil.rmtree(pycache_path)

