class Grandparent:
    def house(self):
        print("Big house")

class Parent(Grandparent):
    def car(self):
        print("Luxury car")

class Child(Parent):
    def bike(self):
        print("Sports bike")

c = Child()
c.house()
c.car()
c.bike()

"""
3. Multilevel Inheritance
📌 Definition:
Multilevel inheritance means a class inherits from a child class, which in turn inherits from another base class.

✅ Characteristics:
Forms a chain of inheritance: Grandparent → Parent → Child.

Helps build layered and progressive functionality.

🧠 Example Use Case:
Animal → Mammal → Human.
"""