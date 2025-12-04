import array

# Create array of integers
arr = array.array('i', [10, 20, 30, 40])

# Definition and Type
print("Type:", type(arr))                      # <class 'array.array'>
print("Array elements:", *arr)

# Array operations
arr.append(50)                                   # Add element to the end
arr.insert(2, 25)                          # Insert at index 2
print("After append & insert:", *arr)

arr.pop()                                       # Remove last element
arr.remove(20)                                  # Remove value 20
print("After pop & remove:", *arr)

print("Index of 30:", arr.index(30))            # Find index of element
print("Count of 10:", arr.count(10))            # Count occurrences

arr.reverse()                                   # Reverse the array
print("Reversed array:", *arr)

print("Buffer info:", arr.buffer_info())        # Memory info (address, size)
print("Type code:", arr.typecode)               # Type ('i', 'f', etc.)

# Update an element
arr[0] = 100
print("After update:", *arr)

# Iterate through array
for item in arr:
    print("Array item:", item)
