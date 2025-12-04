num = int(input("Enter a number: "))

if num >= 0:
    print("Number is positive or zero")
    if num % 2 == 0:
        print("It is even")
    else:
        print("It is odd")
else:
    print("Number is negative")
