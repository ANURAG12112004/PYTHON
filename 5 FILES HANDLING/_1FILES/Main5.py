with open('temp.txt', 'w+') as f:
    f.write("Temporary file content.\n")
    f.seek(0)
    print("After writing, read content:\n", f.read())
