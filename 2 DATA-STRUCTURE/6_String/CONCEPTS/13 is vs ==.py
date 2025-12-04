x = "hello"
y = "hello"
print(x == y)  # True (values)
print(x is y)  # True (same object due to interning)

"""
Operator	Compares	        Example Result
==	        Values (equality)	True
is	        Object identity	    True or False depending on memory reference
"""

# Example showing == vs is with lists

# Different list objects with same content
list1 = [1, 2, 3]
list2 = [1, 2, 3]

print("list1 == list2:", list1 == list2)  # True (contents are equal)
print("list1 is list2:", list1 is list2)  # False (different objects)

# Same list object referenced by two variables
list3 = list1

print("list1 == list3:", list1 == list3)  # True (contents are equal)
print("list1 is list3:", list1 is list3)  # True (same object)
