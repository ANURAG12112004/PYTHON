num = int(input("Enter a number: "))

sum = 0
for i in range(1, num):
    if num % i == 0:
        sum = sum + i

if sum == num:
    print(num, "is Perfect")
else:
    print(num, "is not Perfect")


# A perfect number is a positive integer that is equal to the sum of its proper divisors
# (all divisors except the number itself).
#
# Example: 6
# Divisors of 6 (excluding 6): 1, 2, 3
#
# Sum:
# 1 + 2 + 3 = 6