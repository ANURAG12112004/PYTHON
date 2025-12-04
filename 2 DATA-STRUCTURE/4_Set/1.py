print("\n=== SET ===")
my_set = {10, 20, 30, 40, 20}   # Duplicates are automatically removed

# Definition and Type
print("Type:", type(my_set))  # <class 'set'>
print("Set elements:", my_set)  # Set with unique elements (automatically removes duplicates)

# Add and remove
my_set.add(50)                 # Add element to set
my_set.discard(60)             # Safe remove (no error if element not found)
my_set.remove(30)              # Remove value 30 (raises KeyError if not found)
print("After add/discard/remove:", my_set)

# Pop and clear
popped = my_set.pop()          # Pop a random element
print("Popped element:", popped)

print("Set after pop:", my_set)
popped = my_set.pop()          # Pop a random element
print("Popped element:", popped)
print("Set after pop:", my_set)
my_set.clear()                 # Remove all elements
print("Set after clear:", my_set)

# Set operations: Union, Intersection, Difference, Symmetric Difference
a = {1, 2, 3}
b = {3, 4, 5}

print("Union of a and b:", a.union(b))              # {1, 2, 3, 4, 5}
print("Intersection of a and b:", a.intersection(b))  # {3}
print("Difference (a-b):", a.difference(b))         # {1, 2}
print("Symmetric Difference:", a.symmetric_difference(b))  # {1, 2, 4, 5}

# In-place set operations (update a with the union of a and b)
a.update(b)
print("In-place Union (a):", a)

# Other set functions
print("Length of set:", len(my_set))                # 0
print("Is 20 in set?", 20 in my_set)                # False

# Convert list to set (removes duplicates)
my_list = [1, 2, 2, 3, 3, 4]
converted = set(my_list)
print("Converted from list:", converted)
