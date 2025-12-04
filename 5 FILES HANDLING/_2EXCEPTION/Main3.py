try:
    with open('log.txt', 'a') as f:
        f.write("New log entry\n")
except Exception as e:
    print("Something went wrong:", e)
