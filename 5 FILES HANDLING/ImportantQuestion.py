"""
1. Create a file named 'practice.txt' and write the following lines into it:
    Hi everyone
    we are learning File I/O
    using Java.
    I like programming in Java.

2. Replace all occurrences of the word "Java" with "python" in that file.

3. Check if the word "learning" exists in the file or not, and print a message accordingly.
"""

"""
1. Create a file named 'practice.txt' and write the following lines into it:
    Hi everyone
    we are learning File I/O
    using Java.
    I like programming in Java.

2. Replace all occurrences of the word "Java" with "python" in that file.

3. Check if the word "learning" exists in the file or not, and print a message accordingly.
"""

# Step 1: Write initial content to 'practice.txt'
with open('practice.txt', 'w') as f:
    f.write("Hi everyone\n")
    f.write("we are learning File I/O\n")
    f.write("using Java.\n")
    f.write("I like programming in Java.\n")


# Step 2: Replace "Java" with "python"
def replace_java_with_python(filename):
    with open(filename, 'r') as f:
        content = f.read()

    updated_content = content.replace("Java", "python")

    with open(filename, 'w') as f:
        f.write(updated_content)


replace_java_with_python('practice.txt')


# Step 3: Search for the word "learning"
def search_word(filename, word):
    with open(filename, 'r') as f:
        content = f.read()
        return word in content


# Output result
if search_word('practice.txt', 'learning'):
    print("✅ Word 'learning' found in the file.")
else:
    print("❌ Word 'learning' not found in the file.")
