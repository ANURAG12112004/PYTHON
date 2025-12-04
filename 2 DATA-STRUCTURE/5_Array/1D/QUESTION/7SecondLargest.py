arr = [4, 1, 7, 3]
arr = list(set(arr))  # remove duplicates
arr.sort()
print("Second largest:", arr[-2])
