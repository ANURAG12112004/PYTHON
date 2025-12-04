try:
    with open('data.txt', 'r') as f:
        print(f.read())
except FileNotFoundError:
    print("The file does not exist.")
