

# 🔁 Problem 5 — Performance Tracker (OOP + Decorator + Logging + Tuples)

# Concepts: Decorators, Logging, OOP, Tuples, Time Measurement

# Task:
# Build a decorator called @time_logger that:

# Measures execution time of any function and logs it to a file.

# Then:
# Use it in a class PerformanceTracker with methods:

# sort_large_list() → sorts a large random list.

# find_max_tuple() → finds max value in a list of tuples.

# Example Log:

# 2025-10-09 11:45:23 - INFO - sort_large_list executed in 0.0045 seconds

import time
def timer(func):
    def wrapper():
        print("bro")
        before=time.time()
        func()
        print("function time :",time.time()-before,"seconds")
    return wrapper

@timer
def add():
    print("hi")
    time.sleep(2)    
    
add()
