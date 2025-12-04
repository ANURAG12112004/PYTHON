# 9️⃣ Print pattern (e.g. triangle)
rows = int(input("Enter number of rows: "))

for i in range(1, rows + 1):
    print("*" * i)

"""
How it works:

1st row: Prints * (1 asterisk).
2nd row: Prints ** (2 asterisks).
3rd row: Prints *** (3 asterisks).
4th row: Prints **** (4 asterisks).
5th row: Prints ***** (5 asterisks).
"""
