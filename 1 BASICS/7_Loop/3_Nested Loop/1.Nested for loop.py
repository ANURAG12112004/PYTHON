for i in range(3):
    for j in range(2):
        print(f"i={i}, j={j}")

"""
f-strings
The f before the string tells Python to evaluate any expressions inside {} and 
replace them with their values.

i={i}, j={j} evaluates the value of i and j and 
inserts them into the string at the places marked by {i} and {j}
"""
