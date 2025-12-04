def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)  # Recursive call

num = int(input("Enter a number to find the nth Fibonacci number: "))
print(f"The {num}th Fibonacci number is: {fibonacci(num)}")
