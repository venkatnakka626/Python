#! /usr/bin/env/bash python

import os,shutil

path = r"C:\Users\Windows10\desktop\python"     
dist_path = r"C:\Users\Windows10\desktop\backup"
lst=[]
rem=[]
for file in os.listdir(path):
    # print(file)
    nam,ext = os.path.splitext(file)
    if ext == '.txt':
    #    print(file) 
       lst+=[file] 
    else:
        rem+=[file]

print(lst)         
fold=input("Do you wanr to move that files to new folder(y/n): ")
if fold == 'y':
    name=input("then give a name for it: ")
    try:
        os.mkdir(name)
    except FileExistsError as er:
        print(er)
    
    destination = f"C:\\Users\\Windows10\\desktop\\{name}"
    os.makedirs(destination, exist_ok=True)
    for i in lst:
        print(i)
        shutil.copy(os.path.join(path,i),
                        os.path.join(destination,i))
                    
print("organized sucessfully")                            

