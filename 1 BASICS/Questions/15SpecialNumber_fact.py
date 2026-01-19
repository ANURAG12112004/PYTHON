# A number is called a Special Number if
# the sum of the factorials of its digits is equal to the number itself.

# Example: 145 → 1! + 4! + 5! = 145 → So 145 is a Special Number.

def main():
    num = int(input("Enter a number: "))
    is_special_number(num)


def is_special_number(num):
    temp = num
    s = 0

    while temp > 0:
        d = temp % 10
        f = 1
        for i in range(1, d + 1):
            f = f * i
        s = s + f
        temp = temp // 10

    if s == num:
        print(num, "is a Special Number (Math / Logic Puzzle)")
    else:
        print(num, "is NOT a Special Number (Math / Logic Puzzle)")


main()   # call main like C

