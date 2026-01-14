# 🔟 Check if a number is a palindrome
num = int(input("Enter a number: "))
original = num
rev = 0

while num > 0:
    r = num % 10
    rev = rev * 10 + r
    num = num // 10

if original == rev:
    print("Palindrome")
else:
    print("Not a palindrome")
