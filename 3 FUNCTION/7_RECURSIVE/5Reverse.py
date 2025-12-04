def reverse_string(s):
    if len(s) == 0:
        return s  # Base case: an empty string
    return reverse_string(s[1:]) + s[0]  # Recursive call: reverse the rest + first character

string = input("Enter a string to reverse: ")
print("Reversed string:", reverse_string(string))
