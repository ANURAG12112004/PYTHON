class Father:
    def skills(self):
        print("Farming")

class Mother:
    def knowledge(self):
        print("Cooking")

class Child(Father, Mother):
    def hobby(self):
        print("Singing")

c = Child()
c.skills()
c.knowledge()
c.hobby()

"""
 2. Multiple Inheritance
📌 Definition:
Multiple inheritance is when a child class inherits from more than one parent class.

✅ Characteristics:
The child class has access to attributes and methods of all parent classes.

Python resolves method conflicts using Method Resolution Order (MRO) (left to right).

🧠 Example Use Case:
A SmartPhone class might inherit from both Camera and Phone classes.
"""