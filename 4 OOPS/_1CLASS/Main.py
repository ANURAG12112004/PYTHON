class MyClass:
    class_variable = "I am shared"

    def __init__(self, value):
        self.instance_variable = value

    @classmethod
    def class_method(cls):
        print(f"Accessing: {cls.class_variable}")

    @staticmethod
    def static_method():
        print("I don't access class or instance variables")

MyClass.class_method()
MyClass.static_method()

"""
Class Method (@classmethod)
📌 What It Is:
A method that is bound to the class, not the instance.
It takes cls as the first argument (not self).

🔧 Purpose:
Access or modify class-level variables.
Often used as factory methods to create instances in different ways
"""

"""
Static Method (@staticmethod)
📌 What It Is:
A method that does not access the class or instance.
No self or cls parameter.

🔧 Purpose:
Used for utility/helper functions that are related to the class but don’t need access to class or instance data.
"""

"""
| Feature               | Class Method                                       | Static Method                          |
| --------------------- | -------------------------------------------------- | -------------------------------------- |
| Decorator             | `@classmethod`                                     | `@staticmethod`                        |
| First parameter       | `cls` (class)                                       | No special parameter                   |
| Access class data?    | ✅ Yes                                              | ❌ No                                   |
| Access instance data? | ❌ No                                               | ❌ No                                   |
| Bound to              | The class                                          | The class                              |
| Use case              | Factory methods, access or modify class-level data | Utility functions related to the class |

"""