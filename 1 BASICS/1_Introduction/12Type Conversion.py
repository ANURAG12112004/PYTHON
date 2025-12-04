# str to int
s = "123"
try:
    num = int(s)
    print("Integer:", num)
except ValueError:
    print("Cannot convert to int")

# str to float
s2 = "3.14"
try:
    f = float(s2)
    print("Float:", f)
except ValueError:
    print("Cannot convert to float")

# str to bool
s3 = "True"
b = bool(s3)  # Any non-empty string becomes True
print("Boolean:", b)

# Error case
bad_input = "abc"
try:
    n = int(bad_input)
except ValueError as e:
    print("Error converting 'abc' to int:", e)
