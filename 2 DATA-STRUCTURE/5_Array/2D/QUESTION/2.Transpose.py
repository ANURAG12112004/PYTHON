# Original matrix
matrix = [
    [1, 2, 3],
    [4, 5, 6]
]

rows = len(matrix)
cols = len(matrix[0])

# Transposed matrix
transpose = [[0 for _ in range(rows)] for _ in range(cols)]

# Transposing
for i in range(rows):
    for j in range(cols):
        transpose[j][i] = matrix[i][j]

# Displaying result
print("Transpose Matrix:")
for row in transpose:
    print(row)
