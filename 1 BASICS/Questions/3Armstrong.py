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
