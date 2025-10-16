name="venkat"
age=20
print("hi i am "+name+" and i am "+str(age)+" age old")
print(name.upper())

# name= input("enter your name:")
# print("hello "+name)

# num1 = input("enter 1st number:")
# num2 = input("enter 2nd number:")
# result = float(num1) + float(num2)
# print(result)


def sayhi():
    return "rey mama"

print(sayhi())  

def m(fu):
    def wrapper():
        print("hi")
        fu()
    return wrapper

@m
def m1():
    print("broo")  

m1()


# n1=float(input("enter 1st number:"))
# n2=float(input("enter 2nd number:"))
# op=input("enter operator:")
# if op=="+":
#     print(n1+n2)
# elif op=='-':
#     print(n1-n2)
# else:
#     print("invalid operator")           

i=1
while i<=10:
    i+=1
    if(i==5):
       break 
    print("hi"+str(i))
   
# secret_word = "venkat"
# guess=""
# i=0
# while guess != secret_word and i<5: 
    
#     guess=input("enter secretcode:")
#     print("u have "+str(5-i)+" quesses remaining")
#     i+=1

# print("limit reached come tomorrow")    
print("yess..")


for i in "venkat":
    print(i)

# def translate(phrase):
#     translation = ""
#     for letter in phrase:
#         if letter in "AEIOUaeiou":
#              translation = translation + "g"
#         else:
#              translation=translation+letter    
#     return translation

# a="venkat ."+"N"
# print(a)
# print(translate(input("enter a word: ")))


# try:
    
#     num = int(input("enter a number: "))
#     value=10/0
#     print(num)
# except ZeroDivisionError as err:
#     print(err)
# except ValueError as err:
#     print(err)
 
 
 #reading files
hello_file=open("hello.txt",'r')
print(hello_file.readable())
# print(hello_file.readline())
# print(hello_file.readline())
# print(hello_file.readlines())
for line in hello_file.readlines():
    print(line)
hello_file.close()  

hello_file=open('hello.txt','a')
hello_file.write("i append into that file")


write_file=open("a.txt","w")
print(write_file.writable())
write_file.write("hello bro")


def fun():
    print("i am venkat")
def name():
    a=input("May i know you: ")
    print("hello "+a)    