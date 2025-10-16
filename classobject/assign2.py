# Part 1: Core OOP Structure
# Create a Product Class:

# It should have the following attributes defined in the __init__ method: product_id (string), name (string), price (float), and quantity (integer).

# Implement the __str__ magic method to return a user-friendly string representation like: ID: P101, Name: Laptop, Price: ₹85000.00, Quantity: 10.

# Implement the __repr__ magic method to return a developer-friendly string like: Product('P101', 'Laptop', 85000.00, 10).

# Create an Inventory Class:

# The __init__ method should initialize an empty dictionary called products to store Product objects, with the product_id as the key.

# Create methods to add_product(product), update_quantity(product_id, new_quantity), and get_product(product_id).

# Part 2: Advanced Concepts
# Exception Handling:

# In the Inventory class, modify your methods to handle errors. For example, if you try to get a product that doesn't exist, raise a KeyError with a custom message like "Product not found."

# If add_product is called with a product ID that already exists, raise a ValueError saying "Product ID already exists."

# Decorators:

# Write a decorator called log_activity. When applied to any Inventory method, it should print a log message to the console, like LOG: Calling method 'add_product' with product ID P101.

# Context Manager:

# Create a context manager using contextlib that can be used to "backup" the inventory to a text file.

# When the with block is entered, it should open a file inventory_backup.txt.

# When the with block is exited (even if an error occurs), it should write the string representation of every product in the inventory to the file and ensure the file is closed.





import logging

logging.basicConfig(filename="shopitems.log",level=logging.DEBUG,
                    format="%(asctime)s | %(levelname)s |items:\n %(message)s")
class Product:
    
    def __init__(self,product_id:str,name:str,price:float,quantity:int):
        self.product_id=product_id
        self.name=name
        self.price=price
        self.quantity=quantity
    def __repr__(self):
        return f"Product('{self.product_id}','{self.name}','{self.price}','{self.quantity}')" 
    def __str__(self):
        return 'ID: {}, Name: {}, Price: ${},Quantity: {} '.format(self.product_id,self.name,self.price,self.quantity)
class Store:
    def __init__(self):
        # self.product_id=product_id
        self.Storeproduct={}
    def add_product(self,product):
        self.Storeproduct[product.product_id]=product
    def update_quantity(self):
        print(self.Storeproduct)
        pro_id=input("Product_id: ")
        if pro_id in self.Storeproduct:
            new_Quantity=int(input("enter new Quantity: "))
            new_Quantity+=int(self.Storeproduct[pro_id].quantity)
            self.Storeproduct[pro_id].quantity=new_Quantity        
# Create methods to add_product(product), update_quantity(product_id, new_quantity), and get_product(product_id).        
pro1=Product("P101","Laptop",900.00,10)
pro2=Product("P102","SmartPhone",500.00,5)

shop=Store()
for i in range(1):
    product_id=input("enter name: ")
    name=input("enter name: ")
    prize=input("enter Price: ")
    qunatity=input("enter Quantity")
prod1=Product(product_id,name,prize,qunatity)
shop.add_product(prod1)

# print(shop.Storeproduct["P101"].name)

print(shop.update_quantity())
for pid, prod in shop.Storeproduct.items():
    print(pid, prod.name, prod.quantity)
logging.debug(shop.Storeproduct)




print(pro1.__repr__())
print(pro1.__str__())
        