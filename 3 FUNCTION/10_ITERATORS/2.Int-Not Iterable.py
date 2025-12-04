# Example with an integer
num = 10

try:
    for i in num:
        print(i)
except TypeError as e:
    print(f"Error: {e}")

"""
In Python, an integer (int) is not iterable, 
meaning you cannot loop through an integer like you would with a list, string, or other iterable objects. 
If you attempt to iterate over an integer, you'll get a TypeError
"""