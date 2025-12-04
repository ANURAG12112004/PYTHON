a = [1, 2, 3]
b = [1, 2, 3]
c = a

# 'is' operator
print(a is c)    # True (both refer to the same object in memory)
print(a is b)    # False (a and b are different objects, even though they have the same value)

# 'is not' operator
print(a is not b)  # True
