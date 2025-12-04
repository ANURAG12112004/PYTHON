try:
    with open('/system/read_only.txt', 'w') as f:
        f.write("Trying to write...")
except PermissionError:
    print("You don't have permission to write to this file.")
