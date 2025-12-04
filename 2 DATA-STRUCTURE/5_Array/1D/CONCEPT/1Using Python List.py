arr = [10, 20, 30, 40, 50]

# Accessing elements
print(arr[0])      # First element
print(arr[-1])     # Last element

# Modifying elements
arr[1] = 99
print(arr)

# Adding elements
arr.append(60)       # Add at end
arr.insert(2, 25)    # Add at index 2

# Removing elements
arr.remove(30)       # Remove by value
arr.pop()            # Remove last element

# Traversing array
for item in arr:
    print(item)

# Slicing
print(arr[1:4])      # Elements from index 1 to 3
print(arr[::-1])     # Reversed array
print(arr)
