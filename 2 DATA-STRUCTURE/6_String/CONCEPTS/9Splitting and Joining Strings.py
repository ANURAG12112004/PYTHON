text = "apple,banana,orange"
print(text)

fruits = text.split(",")
print(fruits)  # ['apple', 'banana', 'orange']

joined = "-".join(fruits)
print(joined)  # apple-banana-orange

"""
split() method
Purpose: To break a string into a list based on a separator.
text.split(",") tells Python to split the string at each comma.
Result: A list of strings → ['apple', 'banana', 'orange']
"""

"""
join() method
Purpose: To combine a list of strings into one string using a separator.
"-".join(fruits) means put a dash between each item in the fruits list.
Result: A single string → 'apple-banana-orange'
"""

"""
Summary:
split() → string → list
join() → list → string
"""