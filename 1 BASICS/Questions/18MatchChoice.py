print("Menu:")
print("1. Start")
print("2. Stop")
print("3. Pause")

choice = int(input("Enter choice (1-3): "))

match choice:
    case 1:
        print("Machine Started")
    case 2:
        print("Machine Stopped")
    case 3:
        print("Machine Paused")
    case _:
        print("Invalid Choice")
