class A:
    def methodA(self):
        print("A")

class B(A):
    def methodB(self):
        print("B")

class C(A):
    def methodC(self):
        print("C")

class D(B, C):
    def methodD(self):
        print("D")

d = D()
d.methodA()
d.methodB()
d.methodC()
d.methodD()

"""
5. Hybrid Inheritance
📌 Definition:
Hybrid inheritance is a combination of two or more types of inheritance (e.g., multilevel + multiple).

✅ Characteristics:
Can lead to complex hierarchies.

Requires careful handling of method resolution (MRO).

🧠 Example Use Case:
A ResearchAssistant might inherit from both Student (who inherits from Person) and Employee.
"""
