matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
main_diag = sum(matrix[i][i] for i in range(len(matrix)))
anti_diag = sum(matrix[i][len(matrix)-1-i] for i in range(len(matrix)))
print("Main Diagonal Sum:", main_diag)
print("Anti-Diagonal Sum:", anti_diag)
