def sum_list(lst):
    if len(lst) == 0:
        return 0  # Base case: an empty list
    return lst[0] + sum_list(lst[1:])  # Recursive call: sum first element + sum of the rest

numbers = [1, 2, 3, 4, 5]
print("Sum of the list:", sum_list(numbers))
