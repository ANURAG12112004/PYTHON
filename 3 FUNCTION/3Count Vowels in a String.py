def count_vowels(sentence):
    count = 0
    for char in sentence.lower():
        if char in "aeiou":
            count += 1
    print("Vowel Count:", count)

count_vowels("Python is Awesome")
