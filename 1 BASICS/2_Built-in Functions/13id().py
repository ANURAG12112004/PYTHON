x = 10
print(id(x))  # Outputs memory ID of object x 140705085326536
print(id(x))  # Outputs memory ID of object x 140705085326536

"""
The id() function in Python returns the unique identifier (memory address) for an object. 
This ID is constant for the object during its lifetime.

The ID represents the location in memory where the object is stored. 
Each object in Python has a unique ID, even if there are multiple objects with the same value.
"""