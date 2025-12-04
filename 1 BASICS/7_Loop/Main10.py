# 🔟 Check if a number is a palindrome
num = int(input("Enter a number: "))
original = num
rev = 0

while num > 0:
    rev = rev * 10 + num % 10
    num = num // 10

if original == rev:
    print("Palindrome")
else:
    print("Not a palindrome")
