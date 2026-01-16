num = int(input("Enter a number: "))

if num <= 1:
    print(num, "is not Prime")
else:
    flag = True
    for i in range(2, num):
        if num % i == 0:
            flag = False
            break

    if flag == True:
        print(num, "is Prime")
    else:
        print(num, "is not Prime")
