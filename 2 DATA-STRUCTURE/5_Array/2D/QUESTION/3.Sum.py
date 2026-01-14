matrix = [
    [1, 2],
    [3, 4]
]

total = 0

for i in range(0, len(matrix)):                # Java: for(int i = 0; i < matrix.length; i++)
    for j in range(0, len(matrix[i])):         # Java: for(int j = 0; j < matrix[i].length; j++)
        total = total + matrix[i][j]

print("Total Sum:", total)
