import array

arr = array.array('i', [1, 2, 3, 4, 5])  # 'i' means integer

arr.append(6)
arr.insert(2, 10)
arr.remove(3)
print(arr)

# Access
print(arr[0])
print(arr[-1])


"""
arr = array.array('i', [1, 2, 3, 4, 5])
array.array → Creates a new array.

'i' → Type code for signed integer (each element must be an integer).
[1, 2, 3, 4, 5] → The initial elements in the array.
"""