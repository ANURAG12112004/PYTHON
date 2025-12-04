"""
✅ 1. Implicit Typecasting (Automatic)
Python automatically converts data types when no data is lost in conversion.
This happens during expressions involving different types.
"""

a = 10      # int
b = 3.5     # float

c = a + b   # int + float → float
print(c)        # Output: 13.5
print(type(c))  # <class 'float'>


"""
🔍 Why it happens?
To avoid data loss.

int is converted to float automatically because float can hold integer values.
"""