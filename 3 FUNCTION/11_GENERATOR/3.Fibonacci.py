def fibonacci(limit):
    a, b = 0, 1
    while a <= limit:
        yield a
        a, b = b, a + b

# Generate Fibonacci numbers up to 50
for num in fibonacci(50):
    print(num, end=" ")  # Output: 0 1 1 2 3 5 8 13 21 34
