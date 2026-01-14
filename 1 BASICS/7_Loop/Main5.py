# 5️⃣ Reverse a number
num = int(input("Enter a number: "))
rev = 0

while num > 0:
    r = num % 10
    rev = rev * 10 + r
    num = num // 10

print("Reversed Number:", rev)


# // (Floor Division)
# Integer division karta hai (decimal remove ho jata hai)
# Example: 123 // 10 = 12

# / (Normal Division)
# Float (decimal) result deta hai
# Example: 123 / 10 = 12.3
