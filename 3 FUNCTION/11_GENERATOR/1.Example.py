def simple_gen():
    yield 1 # Generator yield ki value ko print kerta h
    yield 2
    yield 3

gen = simple_gen()  # Creates the generator

# Access values using next()
print(next(gen))  # Output: 1
print(next(gen))  # Output: 2
print(next(gen))  # Output: 3
# print(next(gen))  # Raises StopIteration
