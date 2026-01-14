num = int(input("Enter a number: "))
sum_of_divisors = 0

for i in range(1, num):
    if num % i == 0:
        sum_of_divisors = sum_of_divisors + i

if sum_of_divisors == num:
    print("Perfect Number")
else:
    print("Not a Perfect Number")

"""
A Perfect Number is a positive integer that is equal to the sum of its proper divisors
(excluding the number itself).

✅ Example:
6 is a perfect number because:

Its divisors (excluding 6) are: 1, 2, 3

Sum = 1 + 2 + 3 = 6
"""