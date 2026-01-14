z1 = 5 + 7j
print("Real part:", z1.real)
print("Imaginary part:", z1.imag)

z2 = 3 + 2j
print("Addition:", z1 + z2)
print("Multiplication:", z1 * z2)

# Multiplying two complex numbers:
# (5 + 7j) * (3 + 2j)
# Formula: (a + bj)(c + dj) = (ac − bd) + (ad + bc)j
# Here: a=5, b=7, c=3, d=2
# ac = 5*3 = 15
# bd = 7*2 = 14
# ad = 5*2 = 10
# bc = 7*3 = 21
# Real part = ac - bd = 15 - 14 = 1
# Imag part = ad + bc = 10 + 21 = 31
# Result = 1 + 31j
