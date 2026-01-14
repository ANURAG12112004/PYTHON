matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

rows = len(matrix)

main_diag = 0
anti_diag = 0

for i in range(0, rows):                         # for(int i=0; i<rows; i++)
    main_diag = main_diag + matrix[i][i]         # main diagonal (i,i)
    anti_diag = anti_diag + matrix[i][rows-1-i]  # anti diagonal (i, n-1-i)

print("Main Diagonal Sum:", main_diag)
print("Anti-Diagonal Sum:", anti_diag)
