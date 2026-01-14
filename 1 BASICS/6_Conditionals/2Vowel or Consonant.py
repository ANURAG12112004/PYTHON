ch = input("Enter a character: ").lower()

if ch in "aeiou":
    print("Vowel")

elif ch.isalpha():    # isalpha() checks if it’s a letter (A–Z or a–z)
    print("Consonant")
    
else:
    print("Not an alphabet")
