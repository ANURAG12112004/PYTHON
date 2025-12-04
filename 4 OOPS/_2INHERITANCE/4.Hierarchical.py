class Parent:
    def message(self):
        print("Parent class")

class Child1(Parent):
    def feature1(self):
        print("Child1 feature")

class Child2(Parent):
    def feature2(self):
        print("Child2 feature")

c1 = Child1()
c1.message()
c1.feature1()

c2 = Child2()
c2.message()
c2.feature2()

"""
4. Hierarchical Inheritance
📌 Definition:
Hierarchical inheritance means multiple classes inherit from a single parent class.

✅ Characteristics:
Parent class acts as a base template.

All derived classes can share common features and behaviors.

🧠 Example Use Case:
Animal class inherited by Dog, Cat, and Bird
"""
