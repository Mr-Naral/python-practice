import os

# Create main directory
os.makedirs("cwh/CWH - python 100 days of code", exist_ok=True)

# Create Day folders
for i in range(1, 101):
    os.makedirs(f"cwh/CWH - python 100 days of code/Day {i}", exist_ok=True)

# Create Python files inside each Day folder
for i in range(9, 101):
    with open(f"cwh/CWH - python 100 days of code/Day {i}/Day{i}.py", "w") as f:
        f.write(
f"""# Day {i}
var = "Welcome to Day {i}"
print(var)


day{i}content=''''''
print(day{i}content)

#program
\n\n\n\n\n\n\nprint('--------------------------------------------------')
"""
        )

# Create another directory
os.makedirs("cwh/print_welcome_from_100_files", exist_ok=True)

# Create printWelcome.py WITH CODE INSIDE IT
with open("cwh/print_welcome_from_100_files/printWelcome.py", "w") as f:
    f.write(
"""import importlib.util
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

"""
    )
