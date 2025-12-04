import numpy as np

# 2D List
matrix_list = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# 2D NumPy Array
matrix_numpy = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

# Traversing 2D List
print("Traversing 2D Python List:")
for row in matrix_list:
    for val in row:
        print(val, end=" ")
    print()  # New line after each row

# Traversing 2D NumPy Array
print("\nTraversing 2D NumPy Array:")
for i in range(matrix_numpy.shape[0]):        # number of rows
    for j in range(matrix_numpy.shape[1]):    # number of columns
        print(matrix_numpy[i][j], end=" ")
    print()
