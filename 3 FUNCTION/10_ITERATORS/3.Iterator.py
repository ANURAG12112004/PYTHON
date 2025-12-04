# Creating an iterator from a list
my_list = [1, 2, 3, 4]
iterator = iter(my_list)  # Create an iterator from the iterable

# Using next() to access elements
print(next(iterator))  # Output: 1
print(next(iterator))  # Output: 2
print(next(iterator))  # Output: 3
print(next(iterator))  # Output: 4

# Uncomment the next line to see StopIteration in action:
# print(next(iterator))  # Raises StopIteration


"""
In this example, 
iter(my_list) creates an iterator, and next(iterator) retrieves the next element in the sequence.
"""