import numpy as np

arr = np.array([10, 20, 30, 40])

# Basic operations
print(arr + 5)       # Add 5 to each element
print(arr * 2)       # Multiply each element

# Array properties
print(arr.shape)     # (4,)
print(arr.size)      # 4

# Useful methods
print(np.max(arr))
print(np.min(arr))
print(np.sum(arr))
print(np.mean(arr))
