"""
# Function to check if a number is even
def is_even(x):
    return x % 2 == 0

# List of numbers
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Filter only even numbers
even_numbers = filter(is_even, numbers)

# Convert the filter object to a list and print it
print(list(even_numbers))  # Output: [2, 4, 6, 8, 10]

"""

# Using lambda to filter even numbers
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even_numbers = filter(lambda x: x % 2 == 0, numbers)
print(list(even_numbers))  # Output: [2, 4, 6, 8, 10]

"""
filter() Function
What does filter() do?
filter() filters items from an iterable based on a condition specified by a function and 
returns a new iterable (again, a filter object).

Only items for which the function returns True will be kept.

🧾 Syntax:
filter(function, iterable)

function: A function that returns True or False for each item.
iterable: A collection like a list, tuple, or string.
"""