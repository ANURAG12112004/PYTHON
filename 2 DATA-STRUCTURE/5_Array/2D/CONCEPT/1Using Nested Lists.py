matrix = [[1, 2, 3],[4, 5, 6],[7, 8, 9]]

# Access elements
print(matrix[0][1])  # Output: 2

# Modify elements
matrix[1][2] = 99
print(matrix)

# Print matrix
for row in matrix:
    for col in row:
        print(col, end=" ")
    print()
