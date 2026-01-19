# A number is called a Special Number
# if the sum of its digits plus the product of its digits equals the original number.

# Example: 59
# Digits: 5 and 9
# Sum = 5 + 9 = 14
# Product = 5 × 9 = 45
# 14 + 45 = 59 → So 59 is a Special Number.

def main():
    num = int(input("Enter a number: "))

    is_special_num_programming(num)


def is_special_num_programming(num):
    temp = num
    s = 0
    p = 1

    while temp > 0:
        d = temp % 10
        s = s + d
        p = p * d
        temp = temp // 10

    if (s + p) == num:
        print(num, "is a Special Number (Programming Context)")
    else:
        print(num, "is NOT a Special Number (Programming Context)")


main()
