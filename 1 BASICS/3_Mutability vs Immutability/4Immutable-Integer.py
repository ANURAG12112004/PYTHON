x = 5
print("Before:", x, "| ID:", id(x))

x += 1
print("After:", x, "| ID:", id(x))  # ID changed

#Explanation: You can't change 5. When you add 1, a new number 6 is created