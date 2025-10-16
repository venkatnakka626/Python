# Create a Bank Account System:

# Classes: Account, SavingsAccount, CurrentAccount

# Features: deposit, withdraw, check balance

# Use exception handling for invalid operations

# Add logging to track transactions

# Create a Timer Decorator to measure function execution time.

# Implement a multithreaded file downloader (simulate downloading multiple files concurrently).

from loguru import logger

# logger.debug("venkat") 

class Sbi:
    # limit=02
    all=[]
    a=0
    def __init__(self,Account_number:int,branch:str,amount:int):
        self.Account_number=Account_number
        self.branch=branch
        self.amount=amount
        Sbi.all.append(self)
    #book delatiles
    def __repr__(self):
        return f'book details : {self.Account_number} _ branch: {self.branch} _amount: {self.amount})'
            
        
    
    def deposit(self):
        self.a=input("enter amount :")
        print(f"{self.a} is deposited")
    def withdraw(self):
        self.a=input("enter amount :")
        print(f"{self.a} is withdrawed")
    def checkbalance(self):
        print(f"{self.amount} is your balance")        
        

class Account(Sbi):
    pass

class SavingAccount(Sbi):
    interest=0.8
    total_amount=0
    total=5
    limit=0
    # def __init(self,interest):
    #     self.interest=interest
    def addinterestamount(self):
        self.amount=self.amount+(self.amount * self.interest)    
    def withdraw(self):
        self.a=input("enter amount :")
        print(f"{self.a} is withdrawed")
        self.amount=self.amount - int(self.a)
         
        SavingAccount.limit+=1
        if SavingAccount.limit == SavingAccount.total:
            print("you have reached the Limit of this month")
        else:
            print(f"you have used {SavingAccount.limit} out of {SavingAccount.total} ")      
    def checkbalance(self):
        
        if self.withdraw:
            SavingAccount.total_amount=self.amount-int(self.a)
            if self.amount >= 10000:
                print(f"{self.amount} is your balance")
            else:
                print(f"you don't have minimum balance {self.amount}")
                print("if you gonna do this on not maintaining minimum balance you gonna penalize")
        else:      
            if self.amount >= 10000:
                print(f"{self.amount} is your balance")
            else:
                print("you don't have minimum balance ")
                print("if you gonna do this on not maintaining minimum balance you gonna penalize")
            
class CurrentAccount(Sbi):
    def checkbalance(self):  
        if SavingAccount.amount >= 50000:
            print(f"{self.amount} is your balance")
        else:
            print("you don't have minimum balance ")
            print("if you gonna do this on not maintaining minimum balance you gonna penalize")
            print("it it happens frequently we may freeze the account")

            
acc1=Sbi(1,"satuluru",12000)
SavingAccount.withdraw(acc1)
SavingAccount.checkbalance(acc1)



