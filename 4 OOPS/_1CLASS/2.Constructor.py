class Student:
    # Non-parameterized constructor
    def __init__(self):
        self.name = "Unknown"
        self.age = 0
        print("Non-parameterized constructor called")

    # Method to manually initialize parameters
    def set_details(self, name, age):
        self.name = name
        self.age = age

    # Display method
    def display(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")


class Teacher:
    # Parameterized constructor
    def __init__(self, name, subject):
        self.name = name
        self.subject = subject
        print("Parameterized constructor called")

    # Display method
    def display(self):
        print(f"Name: {self.name}")
        print(f"Subject: {self.subject}")


# Using non-parameterized constructor
print("Using Student class:")
s1 = Student()
s1.set_details("Alice", 20)
s1.display()

print("\nUsing Teacher class:")
# Using parameterized constructor
t1 = Teacher("Mr. Smith", "Mathematics")
t1.display()
