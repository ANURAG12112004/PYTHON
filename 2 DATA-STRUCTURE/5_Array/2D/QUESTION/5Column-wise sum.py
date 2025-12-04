matrix = [
    [1, 2],
    [3, 4]
]
for col in range(len(matrix[0])):
    col_sum = 0
    for row in matrix:
        col_sum += row[col]
    print(f"Sum of column {col+1}:", col_sum)
