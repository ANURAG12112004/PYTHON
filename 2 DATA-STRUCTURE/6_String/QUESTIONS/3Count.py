s = "Python"
vowels = 'aeiouAEIOU'

v = 0
c = 0

for i in range(0, len(s)):               # Java style loop
    ch = s[i]
    if ch in vowels:
        v += 1
    elif ch.isalpha():
        c += 1

print("Vowels:", v, "Consonants:", c)
