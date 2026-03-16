num = int(input("Enter a number: "))

# count digits
temp = num
count = 0
while temp > 0:
    temp = temp // 10
    count = count + 1

# check armstrong
temp = num
sum = 0
while temp > 0:
    digit = temp % 10
    sum = sum + (digit ** count)
    temp = temp // 10

if sum == num:
    print(num, "is Armstrong")
else:
    print(num, "is not Armstrong")

# An Armstrong number is a number that is equal to the sum of its digits
# each raised to the power of the number of digits in the number.
#
# Example: 153
# Digits: 1, 5, 3
#
# Number of digits = 3
#
# Sum:
# 1^3 + 5^3 + 3^3
# = 1 + 125 + 27
# = 153
#
# Since the sum equals the original number,
# 153 is called an Armstrong number.