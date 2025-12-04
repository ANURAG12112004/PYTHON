def factorial(n):
    if n == 1:
        return 1
    return n * factorial(n - 1)

# Get user input for the number
num = int(input("Enter a number to calculate its factorial: "))

# Call the factorial function and print the result
print("Factorial of", num, ":", factorial(num))
