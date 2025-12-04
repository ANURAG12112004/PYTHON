with open('sample.txt', 'r+') as f:
    print("Original content:")
    print(f.read())

    f.seek(0)  # Go back to the beginning
    f.write("UPDATED LINE\n")  # Overwrites the beginning of file
