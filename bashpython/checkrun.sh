# 5. Check Running Processes

# Problem: Show all processes running on your system. Compare Python’s output with Bash ps aux.

# Purpose: Process monitoring.

import subprocess

cmd="ps aux"
files = subprocess.run(cmd, shell=True, capture_output=True, text=True)

print(files.stdout)