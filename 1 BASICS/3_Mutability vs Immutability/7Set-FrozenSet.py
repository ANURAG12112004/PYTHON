# Set (mutable)
my_set = {1, 2, 3}
my_set.add(4)  # Adding an element
print("set (mutable):", my_set, type(my_set))

# Frozenset (immutable)
my_frozenset = frozenset([1, 2, 3])
print("frozenset (immutable):", my_frozenset, type(my_frozenset))

# Attempting to modify frozenset (will cause error)
try:
    my_frozenset.add(5)
except AttributeError as e:
    print("Error adding to frozenset:", e)

"""
| Feature             | `set`                       | `frozenset`                           |
| ------------------- | --------------------------- | ------------------------------------- |
| **Mutable**         | ✅ Yes (can change)          | ❌ No (immutable)                      |
| **Hashable**        | ❌ No                        | ✅ Yes (can be dict keys, set members) |
| **Can add/remove**  | ✅ Yes (`add()`, `remove()`) | ❌ No (no modification allowed)        |
| **Use as dict key** | ❌ No                        | ✅ Yes                                 |

"""