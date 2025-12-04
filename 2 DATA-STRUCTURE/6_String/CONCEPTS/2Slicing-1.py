text = "PythonProgramming"

# Basic slicing
print(text[0:6])     # Python
print(text[6:])      # Programming
print(text[:6])      # Python

# Negative indexing
print(text[-11:])    # Programming
print(text[:-11])    # Python

# Step value
print(text[::2])     # PtoPormig
print(text[::-1])    # gnimmargorPnohtyP (reverse)

"""
String Slicing
Slicing extracts a substring using [start:stop:step].
"""

"""
Syntax Recap:

text[start:stop] → from start index to stop-1
text[start:stop:step] → slice with step
Negative index → counts from the end
"""
