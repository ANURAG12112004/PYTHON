matrix = [
    [1, 2],
    [3, 4]
]

rows = len(matrix)
cols = len(matrix[0])

for c in range(0, cols):                     # for(int c=0; c<cols; c++)
    col_sum = 0
    for r in range(0, rows):                 # for(int r=0; r<rows; r++)
        col_sum = col_sum + matrix[r][c]
    print("Sum of column", c + 1, ":", col_sum)
