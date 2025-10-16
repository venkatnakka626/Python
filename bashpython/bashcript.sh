# 6. Simple Backup Script

# Problem: Copy important files from one folder to a backup folder. Run via Bash or Python.

# Purpose: Introduce automated backups.

import os,subprocess

cmd="cp"

# src_path=r'C:/Users/Windows10/Documents/COA'
# dst_path=r'C:/Users/Windows10/Desktop/backup'

src_path = "/mnt/c/Users/Windows10/Documents/COA"
dst_path = "/mnt/c/Users/Windows10/Desktop/backup"

for file in os.listdir(src_path):
    name,ext=os.path.splitext(file)
    if ext == '.pptx':
        subprocess.call(["cp",os.path.join(src_path,file),dst_path])