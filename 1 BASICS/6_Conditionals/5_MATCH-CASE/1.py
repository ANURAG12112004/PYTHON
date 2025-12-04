"""
🔁 Python Switch Case Alternative (Using match or if-elif)
Python does not have a traditional switch...case statement like C/C++ or Java.
However,starting from Python 3.10,you can use the new match...case syntax — which behaves like a switch-case.
"""

choice = int(input("Enter a number (1-3): "))

match choice:
    case 1:
        print("You selected One")
    case 2:
        print("You selected Two")
    case 3:
        print("You selected Three")
    case _:
        print("Invalid choice")

"""
📝 Notes:
match-case is more readable for many options.

The case _: acts like a default case.

Only use match-case if you're using Python 3.10 or newer.
"""

"""
✅ Equivalent using if-elif-else (For older versions of Python)
choice = int(input("Enter a number (1-3): "))

if choice == 1:
    print("You selected One")
elif choice == 2:
    print("You selected Two")
elif choice == 3:
    print("You selected Three")
else:
    print("Invalid choice")
"""
