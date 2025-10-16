class Employee:
    def __init__(self,first,last,pay):
        self.first=first
        self.last=last
        self.pay=pay
    def fullname(self):
        return '{} {}'.format(self.first,self.last)
    def __repr__(self):
        return 'i am {} {}'.format(self.first,self.last)
    def __str__(self):
        pass
    def __add__(self,other):
        return self.first + " "+ other.last    
emp1=Employee("venkat","nakka",10)
emp2=Employee("sai","G",90)

# print(emp1.fullname())
print(emp1.__repr__())  

print(int.__add__(2,3))
print(str.__add__('a','b'))   
print(Employee.__add__(emp1,emp2))   