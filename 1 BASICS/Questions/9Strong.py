num = int(input("Enter a number: "))

temp = num
sum = 0

while temp > 0:
    digit = temp % 10

    fact = 1
    for i in range(1, digit + 1):
        fact = fact * i

    sum = sum + fact
    temp = temp // 10

if sum == num:
    print(num, "is Strong number")
else:
    print(num, "is not Strong number")

# A Strong Number is a number whose sum of the factorial of its digits
# is equal to the number itself.
#
# Example: 145
# Digits: 1, 4, 5
#
# Factorials:
# 1! = 1
# 4! = 24
# 5! = 120
#
# Sum:
# 1 + 24 + 120 = 145
#
# Since the sum equals the original number,
# 145 is called a Strong Number.