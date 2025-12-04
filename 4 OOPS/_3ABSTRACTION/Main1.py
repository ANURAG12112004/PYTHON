"""
What is Abstraction?
Abstraction is one of the core principles of Object-Oriented Programming (OOP).
It means hiding the internal implementation details and showing only the essential features of an object.

In Python, abstraction is implemented using:
Abstract Classes
Abstract Methods

Python provides the abc module (Abstract Base Classes) to support abstraction.

🔹 Why Use Abstraction?
To define a template for other classes.

To ensure certain methods are implemented in derived classes.

To provide polymorphic behavior.
"""


from abc import ABC, abstractmethod

# Abstract Base Class
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass

# Concrete Class 1
class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

    def perimeter(self):
        return 2 * (self.length + self.width)

# Concrete Class 2
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.1416 * self.radius ** 2

    def perimeter(self):
        return 2 * 3.1416 * self.radius

# Instantiate and use
r = Rectangle(10, 5)
print("Rectangle Area:", r.area())
print("Rectangle Perimeter:", r.perimeter())

c = Circle(7)
print("Circle Area:", c.area())
print("Circle Perimeter:", c.perimeter())
