# 6️⃣ Check if a number is an Armstrong number
num = int(input("Enter a number: "))
temp = num
order = len(str(num))
sum_of_powers = 0

while temp > 0:
    digit = temp % 10
    sum_of_powers = sum_of_powers + digit ** order
    temp = temp // 10

if sum_of_powers == num:
    print("Armstrong number")
else:
    print("Not an Armstrong number")

"""
An Armstrong Number (also called a narcissistic number) 
is a number that is equal to the sum of its own digits raised to the power of the number of digits.

153 is an Armstrong number: 1³ + 5³ + 3³ = 1 + 125 + 27 = 153
"""
