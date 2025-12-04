squares = (x*x for x in range(5))

print(next(squares))  # Output: 0
print(next(squares))  # Output: 1

for num in squares:
    print(num)  # Output: 4 9 16

# A generator expression is similar to a list comprehension but uses () instead of [].