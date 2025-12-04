import numpy as np

# Create a 2D array
matrix = np.array([[1, 2, 3],
    [4, 5, 6]])

# Shape & access
print(matrix.shape)      # (2, 3)
print(matrix[0][1])       # 2
print(matrix[1, 2])       # 6

# Basic operations
print(matrix + 10)        # Add 10 to each element
print(matrix.T)           # Transpose

# Create special 2D arrays
zeros = np.zeros((2, 3))
ones = np.ones((3, 3))
identity = np.eye(3)

print(zeros)
print(ones)
print(identity)
