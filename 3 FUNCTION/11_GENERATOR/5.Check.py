from types import GeneratorType

def gen_func():
    yield 1

g = gen_func()
print(isinstance(g, GeneratorType))  # Output: True

"""
A list stores all values in memory.
A generator yields one value at a time and is much more memory efficient.
"""

