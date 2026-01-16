ch = input("Enter a character: ")

# convert uppercase to lowercase
if 'A' <= ch <= 'Z':
    lower = chr(ord(ch) + 32)
    print("Lowercase =", lower)
else:
    print("Not an uppercase letter")
