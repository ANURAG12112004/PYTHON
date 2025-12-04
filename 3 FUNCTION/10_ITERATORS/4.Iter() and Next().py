# Example: Using iter() and next()
my_tuple = ('a', 'b', 'c', 'd')

# Convert tuple into iterator
iterator = iter(my_tuple)

# Manually iterating using next()
print(next(iterator))  # Output: a
print(next(iterator))  # Output: b
print(next(iterator))  # Output: c
print(next(iterator))  # Output: d

# Uncomment to raise StopIteration error
# print(next(iterator))  # Raises StopIteration
