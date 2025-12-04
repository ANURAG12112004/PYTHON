text = "PythonProgramming"

# Basic slicing
print(text[0:6:1])       # Python           [0:6:1]
print(text[6::1])        # Programming      [6:end:1]
print(text[0:6:1])       # Python           [0:6:1]

# Negative indexing
print(text[-11::1])      # Programming        [-11:end:1]
print(text[0:-11:1])     # PythonPr         [0:-11:1]

# Step value
print(text[0::2])        # Pto rgamn        [0:end:2]
print(text[::-1])        # gnimmargorPnohtyP [end:0:-1] or [::-1]
