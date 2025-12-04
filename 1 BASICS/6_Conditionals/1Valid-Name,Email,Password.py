"""
Here's a Python program that:
Takes name, email, and password as input from the user.
Checks if any field is empty.
Checks if the email contains '@'.
Checks if the password length is less than 4 characters.
"""

# Take input from the user
name = input("Enter your name: ")
email = input("Enter your email: ")
password = input("Enter your password: ")

# Check if any field is empty
if name == "" or email == "" or password == "":
    print("Error: All fields are required.")
else:
    # Check if email contains '@'
    if "@" not in email:
        print("Error: Invalid email. '@' is missing.")

    # Check if password is too short
    if len(password) < 4:
        print("Error: Password is too short. Minimum 4 characters required.")

    # If all checks pass
    if "@" in email and len(password) >= 4:
        print("All inputs are valid.")
