arr = [1, 2, 2, 3, 4, 4]
arr = list(set(arr))
print("Without duplicates:", arr)

"""
🧾 What it does:

set(arr) removes all duplicates (sets only keep unique values).
list(...) converts the set back to a list.
Then it prints the result.
"""