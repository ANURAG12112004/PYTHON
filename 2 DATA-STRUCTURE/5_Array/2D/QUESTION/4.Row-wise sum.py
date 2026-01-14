matrix = [
    [1, 2],
    [3, 4]
]

for i in range(0, len(matrix)):              # for(int i=0; i<matrix.length; i++)
    row_sum = 0
    for j in range(0, len(matrix[i])):       # for(int j=0; j<matrix[i].length; j++)
        row_sum = row_sum + matrix[i][j]
    print("Sum of row", i + 1, ":", row_sum)
