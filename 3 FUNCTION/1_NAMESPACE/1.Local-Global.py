x = 10  # Global variable

def func():
    y = 5  # Local variable
    print("Inside:", y)

func()
print("Outside:", x)

"""

Python Namespace
A namespace is like a box or container where names (variables, functions, classes, etc.) are stored.


Types of Namespaces:

Namespace	          Meaning
Local	              Inside a function
Global	              Outside functions, available everywhere
Built-in	          Python's own names (like print, len)

Local and Global Variables

🔸 Local Variable:
Declared inside a function
Can only be used inside that function

🔸 Global Variable:
Declared outside any function
Can be used anywhere

"""