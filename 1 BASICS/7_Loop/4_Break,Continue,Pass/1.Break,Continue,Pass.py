"""
break:
Exits the loop completely.

continue:
Skips the rest of the current iteration and proceeds to the next iteration.

pass:
A placeholder that does nothing,
useful in places where code is syntactically required but no operation is needed.
"""

for i in range(1, 6):
    if i == 2:
        print(f"Skipping iteration where i = {i} (continue)")
        continue  # Skips the current iteration when i is 2
    elif i == 4:
        print(f"Stopping the loop when i = {i} (break)")
        break  # Exits the loop when i is 4
    else:
        print(f"Executing normal iteration where i = {i} (pass)")
        pass  # Placeholder, doesn't do anything
