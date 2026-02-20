print("Menu:")
print("1. Add")
print("2. Subtract")
print("3. Multiply")

choice = int(input("Enter your choice (1-3): "))

if choice == 1:
    print("You selected Addition")
elif choice == 2:
    print("You selected Subtraction")
elif choice == 3:
    print("You selected Multiplication")
else:
    print("Invalid Choice")
