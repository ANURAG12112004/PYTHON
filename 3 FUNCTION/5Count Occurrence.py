def count_occurrences(lst, element):
    count = lst.count(element)
    print(f"The element '{element}' appears {count} times in the list.")

# Example Usage
lst = [1, 2, 3, 4, 2, 2, 5, 6, 2]
count_occurrences(lst, 2)  # Output: The element '2' appears 4 times in the list.
