# Class definition
class Person:
    def __init__(self, name, age):  # Constructor method
        self.name = name  # Instance variable
        self.age = age

    def greet(self):  # Instance method
        print(f"Hi, I'm {self.name} and I'm {self.age} years old.")

# Object creation
p1 = Person("Alice", 30)
p1.greet()
