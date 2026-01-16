text = input("Enter a string: ")

# make reverse
rev = ""
for ch in text:
    rev = ch + rev   # adding character in front

if text == rev:
    print(text, "is Palindrome")
else:
    print(text, "is not Palindrome")
