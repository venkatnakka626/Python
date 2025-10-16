f=open("DiskusageMoniter.txt",'r')
# lines = f.stdout.strip().split("")
lst=[]
for file in f.readlines():
    parts=file.split()
    print(parts)
    lst.extend(parts)
print(lst)

for i in range(1,len(lst)):
    print(lst[i])
    if lst[i].endswith('%'):
        usage = int(lst[i].replace("%", ""))
        print(usage, type(usage))  # now an integer

        
            
# if t==1: 
#     for file in f.readlines():
#         parts=file.split()
#         print(parts)
#         print(f"{parts[0]} as excends")    