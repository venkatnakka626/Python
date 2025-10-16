# 7. Count Lines in Files

# Problem: Given a text file, count total lines. Cross-check with Bash wc -l.

# Purpose: Learn file reading & comparison with shell utilities

import os,subprocess,shutil

# f=open("file1.txt",'w')
# f.write("hi broo \n")
# f.write("i am venkat \n")

f1=open("file1.txt",'r')
for line in f1.readlines():
    print(line)
f=subprocess.run(["wc","-w","file1.txt"])
print(f) 
f=subprocess.run(["wc","-l","file1.txt"])
print(f)   