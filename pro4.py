

# 📦 Problem 4 — Inventory Management System (Dict + OOP + Logging)

# Concepts: Dictionaries, OOP, Logging, File Persistence

# Task:
# Implement an inventory system for a small store:

# Each product has: name, price, and quantity.

# Store products in a dictionary (key = product_id).

# Requirements:

# Implement methods:

# add_item()

# update_quantity()

# purchase_item()

# Add logging for all operations (e.g., "Added item ID101", "Purchased item ID103").

# When the program exits, save the inventory to a JSON file for persistence.

import logging,json

items={}
class Product:
    
    def __init__(self,name,id,price,qunatity):
        
        self.name=name
        self.price=price
        self.quantity=qunatity
        self.id=id
    def add_item(self):
        items[self.id]={"name":self.name,"price":self.price,"quantity":self.quantity}  
        return items[self.id] 
    def update_item(self,id,quantity):
        if id == self.id:
            print("yes")
            self.quantity+=quantity
            print(self.quantity)
            items[self.id]={"name":self.name,"price":self.price,"quantity":self.quantity} 
    def purchase(self,id,name):
        if id == self.id:
            with open("pro4.json",'w') as f:
                json.dump(items[id],f,indent=4)
            del items[id]
                   
p1=Product("maggie","id-1",20,100)
p2=Product("yieppe","id-2",20,100)
print(p1.add_item())
p1.update_item("id-1",20)
print(p2.add_item())

p2.purchase("id-1","maggie")
print(items)
               
            
        