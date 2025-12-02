import subprocess
import re
import sys

# Check Python version
if sys.version_info.major < 3:
    print("This script requires Python 3. Please use a Python 3 environment.")
    sys.exit(1)

# Install packages from requirements.txt
with open("requirements.txt", "r") as f:
    requirements = f.readlines()

for requirement in requirements:
    requirement = requirement.strip()
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", requirement])
    except subprocess.CalledProcessError as e:
        print(f"Error installing {requirement}: {e}")
        continue

print("All packages installed successfully.")
