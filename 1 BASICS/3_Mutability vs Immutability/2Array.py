arr = [10, 20, 30, 40, 50]

print("Before:", arr)

# Modify the first element
arr[0] = 100

# Modify the second-to-last element (index -2)
arr[-2] = 400

print("After:", arr)

"""
# Index:  0   1   2   3   4   → forward
# Index: -5  -4  -3  -2  -1   → backward

✅ Forward Indexing
Starts from 0 and moves right.
Used to access elements from the start of the list

✅ Backward Indexing (Negative Indexing)
Starts from -1 and moves left.
Used to access elements from the end of the list.
"""