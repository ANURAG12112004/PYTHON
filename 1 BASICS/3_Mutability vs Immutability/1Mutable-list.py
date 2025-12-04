# Lists are mutable
arr = [1, 2, 3]
print("Before:", arr, "| ID:", id(arr))

arr[0] = 10             # Modifying an element
arr.append(4)           # Adding a new element
print("After:", arr, "| ID:", id(arr))  # Same ID — it's mutable
