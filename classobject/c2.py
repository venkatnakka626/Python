from c1 import Job


emp1=Job("venkat",2)
emp1._name="vasanth"

print("yes: ",emp1.read_only)


# emp1=Jobs('venkat',1,21)

# emp1.amount=900
# emp1.pay=10
# print(emp1.amount)
# emp1.updat1()

# print(emp1.amount)





class Phone(Job):
    all=[]
    def __init__(self,name:str,id:int,brand:str,model,price=0,broke=0):
        self.brand=brand
        self.model=model
        self.price=price
        self.broke=broke
        super().__init__(
            name,brand
        )
        Phone.all.append(self) 

p1=Phone("vivo",2201,"china",500)
        
# print(p1.name)
# print(Phone.all)
# print(Job.all)   

    