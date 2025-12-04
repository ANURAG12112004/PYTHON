"""
super() is a built-in function used to call methods of the parent class.
It is especially useful in inheritance when you want to extend the functionality of the base class without
repeating code.
"""

class Parent:
    def greet(self):
        print("Hello from Parent")

class Child(Parent):
    def greet(self):
        super().greet()  # Call parent method
        print("Hello from Child")

c = Child()
c.greet()
