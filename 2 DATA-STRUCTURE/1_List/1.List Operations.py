# Creating a list
fruits = ["apple", "banana", "cherry", 1, 2]

# Accessing elements
print("First fruit:", fruits[0])       # apple

# Printing list in one line (space-separated)
print("\nFruits (space-separated):", *fruits)

# Printing list in one line (comma-separated)
print("\nFruits (comma-separated):", *fruits, sep=", ")

# Modifying a value
fruits[1] = "blueberry"
print("\nUpdated list:", fruits)        # ['apple', 'blueberry', 'cherry']

# Adding items
fruits.append("orange")
fruits.insert(1, "kiwi")
print("\nAfter additions:", fruits)     # ['apple', 'kiwi', 'blueberry', 'cherry', 'orange']

# Removing items
fruits.remove("cherry")
popped = fruits.pop()
print("\nRemoved last item:", popped)
print("List now:", fruits)

# Sorting
fruits.sort()
print("\nSorted list:", fruits)

# Reversing
fruits.reverse()
print("\nReversed list:", fruits)

# List comprehension
fruit_lengths = [len(i) for i in fruits]
print("\nLength of each fruit name:", fruit_lengths)
