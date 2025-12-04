# Function that prints name, age, city using keyword arguments
def show_info(**info):
    # Go through each item in the info dictionary
    for key in info:
        print(key, ":", info[key])

# Call the function with named values
show_info(name="John", age=30, city="Delhi")

"""
**kwargs → multiple keyword arguments
"""