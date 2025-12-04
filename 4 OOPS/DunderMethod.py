"""
Dunder Methods (Magic Methods)
📌 What Are Dunder Methods?
Dunder means “double underscore”, e.g., __init__, __str__, __len__.
Also known as magic methods.

Python uses them to perform special operations like
object construction, representation, comparison, operator overloading, etc.
"""

"""
| Method     | Purpose                        | Example Use                   |
| ---------- | ------------------------------ | ----------------------------- |
| `__init__` | Constructor                    | Called when object is created |
| `__str__`  | String representation          | `print(object)`               |
| `__repr__` | Official string representation | For debugging                 |
| `__len__`  | Length                         | `len(object)`                 |
| `__eq__`   | Equality (`==`)                | `a == b`                      |
| `__lt__`   | Less than (`<`)                | `a < b`                       |
| `__add__`  | Addition (`+`)                 | `a + b`                       |
"""

class Book:
    # __init__ is a constructor called automatically when an object is created
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    # __str__ returns a user-friendly string representation of the object
    def __str__(self):
        return f"'{self.title}' by {self.author}"

    # __repr__ returns an official string used for debugging
    def __repr__(self):
        return f"Book('{self.title}', '{self.author}', {self.pages})"

    # __len__ returns the number of pages when len() is used
    def __len__(self):
        return self.pages

    # __eq__ is used to compare two objects using ==
    def __eq__(self, other):
        return self.pages == other.pages

    # __lt__ is used to compare two objects using <
    def __lt__(self, other):
        return self.pages < other.pages

    # __add__ is used to define behavior for the + operator
    def __add__(self, other):
        # Combines two books into one
        new_title = f"{self.title} & {other.title}"
        new_author = f"{self.author} and {other.author}"
        new_pages = self.pages + other.pages
        return Book(new_title, new_author, new_pages)


# Create book objects
book1 = Book("Python Basics", "Alice", 300)
book2 = Book("Advanced Python", "Bob", 400)

# Use __str__
print(book1)  # Output: 'Python Basics' by Alice

# Use __repr__
print(repr(book2))  # Output: Book('Advanced Python', 'Bob', 400)

# Use __len__
print("Pages in book1:", len(book1))  # Output: 300

# Use __eq__
print("Are both books equal in length?", book1 == book2)  # Output: False

# Use __lt__
print("Is book1 shorter than book2?", book1 < book2)  # Output: True

# Use __add__
combined_book = book1 + book2
print("Combined book:", combined_book)  # Uses __str__
print("Combined book pages:", len(combined_book))  # Uses __len__

"""
'Python Basics' by Alice
Book('Advanced Python', 'Bob', 400)
Pages in book1: 300
Are both books equal in length? False
Is book1 shorter than book2? True
Combined book: 'Python Basics & Advanced Python' by Alice and Bob
Combined book pages: 700
"""