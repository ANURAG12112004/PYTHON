with open('temp.txt', 'a+') as f:
    f.write("Appending via a+ mode.\n")
    f.seek(0)
    print("Full content after append:\n", f.read())
