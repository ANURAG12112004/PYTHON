# ===========================
# 📚 DICTIONARY IN PYTHON
# ===========================

print("\n=== DICTIONARY ===")
# Creating a dictionary
person = {
    "name": "Alice",
    "age": 30,
    "is_student": False,
    "courses": ["Math", "Science"]
}

# Accessing elements in a dictionary (using get())
print("\nAccessing elements:")
print("Name:", person.get("name"))
print("Age:", person.get("age"))
print("Is student:", person.get("is_student"))
print("Course:", person.get("courses"))
print("Address (default):", person.get("address", "Not Found"))

# Modifying dictionary
print("\nModifying dictionary:")
person["age"] = 31
person["address"] = "123 Main St"
person.update({"email": "alice@example.com"})
print(person)

# Removing elements from a dictionary
print("\nRemoving elements:")
removed_value = person.pop("age", "Key Not Found")   # safe pop with default
print("Removed 'age':", removed_value)

person.pop("address", None)   # safe remove
print("After removing 'address':", person)

# Looping through dictionary (items are always safe)
print("\nLooping through the dictionary:")
for key, value in person.items():
    print(f"{key}: {value}")

# Dictionary comprehension
print("\nDictionary comprehension:")
squares = {x: x**2 for x in range(1, 6)}
print("Squares Dictionary:", squares)

# Nested dictionaries
print("\nNested dictionaries:")
people = {
    "Alice": {"age": 30, "email": "alice@example.com"},
    "Bob": {"age": 25, "email": "bob@example.com"}
}
print("People:", people)
print("Alice's email:", people.get("Alice", {}).get("email", "Not Found"))

# Dictionary Methods
print("\nUsing dictionary methods:")
keys = person.keys()
print("Keys:", keys)
values = person.values()
print("Values:", values)
items = person.items()
print("Items:", items)

# Copying a dictionary
person_copy = person.copy()
print("Copied dictionary:", person_copy)

# Checking if a key exists in the dictionary
print("\nChecking key existence:")
print("Is 'name' a key?", "name" in person)
print("Is 'address' a key?", "address" in person)

# Creating a dictionary from two lists (keys and values)
keys = ["name", "age", "is_student"]
values = ["Alice", 30, False]
dict_from_lists = dict(zip(keys, values))
print("\nDictionary from lists:", dict_from_lists)

# Clearing the dictionary
person.clear()
print("\nAfter clearing the dictionary:", person)

# Deleting the dictionary
# del person
