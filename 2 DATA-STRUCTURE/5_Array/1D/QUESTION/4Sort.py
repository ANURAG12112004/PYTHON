import array

# Create an array of integers
arr = array.array('i', [5, 2, 9, 1, 7])

# Sort the array using sorted() and convert back to array
sorted_arr = array.array('i', sorted(arr))

print("Original array:", arr)
print("Sorted array:  ", sorted_arr)


""" 
2. Using NumPy (optional, more powerful):

import numpy as np
arr = np.array([5, 2, 9, 1, 7])
sorted_arr = np.sort(arr)
print("Original array:", arr)
print("Sorted array:  ", sorted_arr)

"""