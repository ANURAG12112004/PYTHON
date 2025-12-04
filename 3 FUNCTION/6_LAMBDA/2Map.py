"""
# Function to square a number
def square(x):
    return x * x

# List of numbers
numbers = [1, 2, 3, 4, 5]

# Apply 'square' function to each item in 'numbers'
squared_numbers = map(square, numbers)

# Convert the map object to a list and print it
print(list(squared_numbers))  # Output: [1, 4, 9, 16, 25]

"""

# Using lambda to square numbers
numbers = [1, 2, 3, 4, 5]
squared_numbers = map(lambda x: x * x, numbers)
print(list(squared_numbers))  # Output: [1, 4, 9, 16, 25]

"""
map() Function

What does map() do?
map() applies a function to every item in an iterable (e.g., list, tuple) and 
returns a new iterable (specifically, a map object) with the results.

You can think of it as mapping a function to each item.

🧾 Syntax:
map(function, iterable)

function: A function that you want to apply to each item.
iterable: A collection like a list, tuple, or string.
"""