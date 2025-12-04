my_tuple = (10, 20, 30, 10, 40)

# Access
print("Element at index 1:", my_tuple[1])              # 20
print("Last element:", my_tuple[-1])                   # 40

# Count
print("Count of 10:", my_tuple.count(10))              # 2

# Index
print("Index of 30:", my_tuple.index(30))              # 2

# Length
print("Length of tuple:", len(my_tuple))               # 5

# Membership test
print("Is 20 in tuple?", 20 in my_tuple)               # True

# Iteration (in one line)
print("All elements:", *my_tuple)                      # 10 20 30 10 40

# Nested/Unpacking
nested = (1, (2, 3))
x, (y, z) = nested
print("Unpacked nested tuple:", x, y, z)               # 1 2 3

a, b = (10, 20)
print("Unpacked a, b:", a, b)                          # 10 20

#🔒Note: Tuples don’t support .append(), .remove(), etc., because they're immutable.

"""
🔍 Explanation:
nested is a tuple with two elements:
The first element is the integer 1
The second element is another tuple (2, 3)

You unpack it like this:
x gets the first element → 1
(y, z) gets the second element → tuple (2, 3)
So y = 2, z = 3

This is called nested unpacking — you're unpacking a tuple that contains another tuple.
"""