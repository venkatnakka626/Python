# def f1(func):
#     def wrapper():
#         print("hi")
#         func()
#         print("bro")
#     wrapper()

# def f2():
#     print("venkat")

# f1(f2) 


# def f1(func):
#     def wrapper():
#         print("hi")
#         func()
#         print("bro")
        
#     return wrapper

# def f2():
#     print("venkat")

# f1(f2)() #==>decoratores comes to action

 
def f1(func):
    def wrapper():
        print("hi")
        # func()
        print("bro")
        
    return wrapper
@f1 #=>calling func() is inerseted into f2 automatically if not there  
def f2():
    print("venkat")

f2()


def f1(func):
    def wrapper(*args,**kwargs):
        print("hi")
        func(*args,**kwargs)
        print("bro")
    return wrapper
@f1
def f2(a):
    print(a)
    
f2("venkat")    
             
#timer decorator

import time

def timer(func):
    def wrapper():
        before=time.time()
        print(before)
        print(time.time())
        func()
        print("function took: ",time.time()-before,"seconds")
    return wrapper

# class A:
@timer
def a():
    # print("venkat")
    time.sleep(3)
a()        
    
                 