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

# Accessing elements in a dictionary
print("\nAccessing elements:")
print("Name:", person["name"])            # Access by key
print("Age:", person.get("age"))          # Safe access using get()
print("Is student:", person["is_student"])
print("Course:", person["courses"])
print("Address (default):", person.get("address", "Not Found"))  # Default if key doesn't exist

# Modifying dictionary
print("\nModifying dictionary:")
person["age"] = 31
person["address"] = "123 Main St"
person.update({"email": "alice@example.com"})  # Update with new key-value pair
print(person)

# Removing elements from a dictionary
print("\nRemoving elements:")
removed_value = person.pop("age")
print("Removed 'age':", removed_value)
del person["address"]
print("After removing 'address':", person)

# Looping through a dictionary
print("\nLooping through the dictionary:")
for key, value in person.items():
    print(f"{key}: {value}")

# Dictionary Comprehension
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
print("Alice's email:", people["Alice"]["email"])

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
print("Is 'name' a key?", "name" in person)  # True
print("Is 'address' a key?", "address" in person)  # False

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
