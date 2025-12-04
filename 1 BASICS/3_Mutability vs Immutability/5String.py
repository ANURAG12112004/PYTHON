s = "hello"
print("Before:", s, "| ID:", id(s))

s = s + " world"
print("After:", s, "| ID:", id(s))  # ID changed

#Explanation: Strings can't be modified in place; a new string is created when you "change" it.