n = int(input("Enter number of terms: "))  # User input for number of terms
a, b = 0, 1  # Initializing the first two Fibonacci numbers

for _ in range(n):
    print(a, end=' ')  # Print the current Fibonacci number on the same line
    sum = a + b  # Calculate the sum of the two numbers
    a = b  # Update 'a' to 'b' for the next iteration
    b = sum  # Update 'b' to the new sum for the next iteration

"""
Explanation:
end=' ': This ensures the numbers are printed on the same line, with a space between them.

Instead of using a new line after each print(a), this keeps everything on the same line
"""