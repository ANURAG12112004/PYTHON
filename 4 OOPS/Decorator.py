"""
What is a Decorator?
A decorator is a function that modifies the behavior of another function or method without changing its code.

It's a powerful tool for:

Logging
Access control
Timing
Caching
Pre/post-processing
"""

# Define a simple decorator function
def greet_decorator(func):
    def wrapper():
        print("Hello! 👋")   # Code before original function
        func()               # Call the original function
        print("Goodbye! 👋") # Code after original function
    return wrapper

# Apply the decorator using @ syntax
@greet_decorator
def say_name():
    print("My name is Python.")

# Call the decorated function
say_name()


"""
func()	Calls the original function
Return wrapper	Decorator returns the modified function
"""