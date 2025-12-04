a = 5    # 0101 in binary
b = 3    # 0011 in binary

# Bitwise AND
print(a & b)  # 1  (0101 & 0011 = 0001)

# Bitwise OR
print(a | b)  # 7  (0101 | 0011 = 0111)

# Bitwise XOR
print(a ^ b)  # 6  (0101 ^ 0011 = 0110)

# Bitwise NOT
print(~a)     # -6 (invert all bits of a)

# Left Shift
print(a << 1)  # 10 (Shift left by 1 bit, binary 0101 becomes 1010)

# Right Shift
print(a >> 1)  # 2  (Shift right by 1 bit, binary 0101 becomes 0010)
