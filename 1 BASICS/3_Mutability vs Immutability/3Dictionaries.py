# Dictionaries are mutable
person = {"name": "Alice", "age": 25}
print("name")
print("\nBefore:", person, "| ID:", id(person))
person["age"] = 26
print("After:", person, "| ID:", id(person))  # Same ID
