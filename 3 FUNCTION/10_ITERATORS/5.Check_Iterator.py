import collections.abc

# Example of an iterator
my_list = [1, 2, 3]
iterator = iter(my_list)  # Creating an iterator

# Check if the object is an iterator
print(isinstance(iterator, collections.abc.Iterator))  # Output: True

# Example of a non-iterator (a list)
my_list = [1, 2, 3]

# Check if the object is an iterator
print(isinstance(my_list, collections.abc.Iterator))  # Output: False


"""
Explanation:

collections.abc.Iterator is a class in the collections.abc module that provides a base class for all iterators.

isinstance() checks whether the object is an instance of a particular class or its subclass.
"""