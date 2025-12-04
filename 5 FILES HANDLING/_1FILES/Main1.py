# Open the file in read mode
with open('sample.txt', 'r') as f:
    content = f.read()
    print("Using read():\n", content)

# Using readlines()
with open('sample.txt', 'r') as f:
    lines = f.readlines()
    print("Using readlines():")
    for line in lines:
        print(line.strip())

"""
🔧 What .strip() Removes:
By default, it removes:
Whitespace (\n, \t, space)
Newlines at the start or end
So " Apple\n".strip() → "Apple"
"""