s = "Python"
vowels = 'aeiouAEIOU'
v = sum(1 for i in s if i in vowels)
c = sum(1 for i in s if i.isalpha() and i not in vowels)
print("Vowels:", v, "Consonants:", c)  # Output: Vowels: 1 Consonants: 5
