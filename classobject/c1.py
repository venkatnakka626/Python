import csv
class Job:
    all=[]
    def __init__(self,name:str,id):
        self._name=name
        self.id=id
        Job.all.append(self)  #which make them into a lsit of items           
    def __repr__(self):
        return f"Job({self._name},{self.id})"
    @property
    def read_only(self):
        return self._name
    # @classmethod
    # def instantiate_from_csv(cls):
    #     with open("emp.csv",'r') as f:
    #         reader=csv.DictReader(f)
    #         jobs=list(reader)
    #     for item in jobs:
    #         print(item)     
    @staticmethod
    def is_integer(num):
        if isinstance(num,float):
            return num.is_integer()    
        elif isinstance(num,int):
            return True
        # else:
        #     return False
# Job.instantiate_from_csv()
print(Job.is_integer(9.9))
emp1=Job("venkat",1)  
emp2=Job("sai",2)

print(": ",Job.all)




# print(emp1.name)
# print(emp2.name)

class Jobs:
    pay=5
    def __init__(self,name,id,age):
        assert id >=0 , f'{id} is not geater than 0'
        assert age >=0 ,f'{age} is not geater than 0'
        self.name=name
        self.id=id
        self.age=age

    def fullname(self):
        return '{} {}'.format(self.name,self.id)  
    @staticmethod
    def mul(id, age):
        return id * age
    def ml(self):
        self.age = self.age * Jobs.pay 
    def update(self):
        self.age = self.age * self.pay 
    def updat1(self):
        self.amount=self.amount * self.pay 


employee=[
    Jobs("venkat",210626,21),
    Jobs("vasanth",1,22)
    ]

employee[1].pay=1000
employee[1].update()
print(employee[1].age)
employee[0].update()
print(employee[0].age)

# print(employee[0])
# print("amount: ",employee[0].ml())
# print(employee[0].mul(employee[0].id,employee[0].age))
# r=Jobs.mul(employee[1].id,employee[0].age)
# print(Jobs.mul(2,5))
# print(r) 
 

print(employee[0].fullname())
print(Jobs.fullname(employee[1]))  

# for i in employee:
#     print(i.name)
#     print(i.id)
#     print(i.age)

# class fun():
    

 
print("___________")
for instance in Job.all:
    print(instance._name) 
print("___________")    
print(Job.all)    