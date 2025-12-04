# 7️⃣ Fibonacci series up to N terms
n = int(input("Enter number of terms: "))
a, b = 0, 1  # Initializing the first two Fibonacci numbers

for _ in range(n):
    print(a)  # Print the current Fibonacci number
    sum = a + b  # Calculate the sum of the two numbers
    a = b  # Update 'a' to 'b' for the next iteration
    b = sum  # Update 'b' to the new sum for the next iteration

"""
| `for i in range(n)` | Use when you need the index `i`                                     |
| ------------------- | ----------------------------------------------------------------------- |
| `for _ in range(n)` | Use when you're just looping `n` times and **don’t need the index |

"""