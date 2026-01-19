s = "Hello World"

vowels = "aeiouAEIOU"
v_count = 0
c_count = 0

for ch in s:
    if ch.isalpha():          # ensure it's alphabet
        if ch in vowels:
            v_count = v_count + 1
        else:
            c_count = c_count + 1

print("Vowels =", v_count)
print("Consonants =", c_count)
