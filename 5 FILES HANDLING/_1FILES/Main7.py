# Writing binary
with open('binary.dat', 'wb') as f:
    f.write(b'\x41\x42\x43')  # Writes ABC in binary

# Reading binary
with open('binary.dat', 'rb') as f:
    binary_data = f.read()
    print("Binary content:", binary_data)
