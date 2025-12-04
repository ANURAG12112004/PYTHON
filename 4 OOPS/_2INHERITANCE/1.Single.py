class Parent:
    def display(self):
        print("Parent class")

class Child(Parent):
    def show(self):
        print("Child class")

c = Child()
c.display()
c.show()

"""
1. Single Inheritance
📌 Definition:
Single inheritance is when a child class inherits from a single parent class.

✅ Characteristics:
Simplest form of inheritance.

Promotes code reusability from a base class.

🧠 Example Use Case:
A Car class might inherit from a generic Vehicle class.
"""