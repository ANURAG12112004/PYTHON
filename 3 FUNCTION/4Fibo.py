def fibonacci(n):
    a, b = 0, 1
    print("Fibonacci series up to", n, "terms:")
    for i in range(n):
        print(a, end=" ")
        a, b = b, a + b

fibonacci(10)  # Output: 0 1 1 2 3 5 8 13 21 34
