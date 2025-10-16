# 3. Disk Usage Monitor

# Problem: Check how much storage space is left in your system. Python should read disk space and warn if usage crosses a limit.

# Purpose: Learn system monitoring.

# You’ll Learn: Python system calls vs. Bash df -h.
#! /usr/bin/env python

import subprocess

cmd = "df -h"

# Run and capture output
files = subprocess.run(cmd, shell=True, capture_output=True, text=True)

# Write captured output to a file
with open("DiskusageMoniter.txt", "w") as f:
    f.write(files.stdout)

print("process complete ✅")
