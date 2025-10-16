# 🧠 Problem 3 — Data Sanitizer (Decorators + Error Handling + Logging)

# Concepts: Custom Decorators, Error Handling, Logging

# Task:
# Create a decorator called @validate_data that:

# Checks if all function arguments are of the correct data type (use type hints).

# If validation fails, logs an error to error.log and skips function execution.

# Example:

# @validate_data
# def process_data(names: list, marks: dict):
#     print("Data processed successfully!")


# If someone calls process_data("Alice", {"math": 90}), it should log:

# 2025-10-09 11:00:00 - ERROR - Invalid data types passed to process_data


import logging

logging.basicConfig(level=logging.DEBUG,filename="pro3.txt",
                    format= "%(asctime)s %(levelname)s %(message) s")
logger=logging.getLogger("my logger")
def validate_data(func):
    def wrapper(a,b):
        
        if type(a) == list and type(b) == dict: 
            print("hi")
            func(a,b)
        else:
            print("Invalid data types passed to process_data")  
            logger.error("Invalid data types passed to process_data")  
        print("completed")
    return wrapper

@validate_data
def process_data(names:list,marks:dict):
    print(names)
    print(marks)
    print("data processed")    
    logger.debug("data processed")  
process_data([1,2],{"venkat":1})