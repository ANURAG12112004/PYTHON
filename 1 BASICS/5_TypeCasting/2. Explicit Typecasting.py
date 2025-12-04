"""
✅ 2. Explicit Typecasting (Manual)
You manually convert one type into another using type functions:
int()
float()
str()
bool()
"""

# Float to int (decimal part removed)
a = 3.9
b = int(a)
print(b)  # 3

# Int to float
x = 5
y = float(x)
print(y)  # 5.0

# Int to string
n = 100
s = str(n)
print(s, type(s))  # "100" <class 'str'>

# String to int
s = "123"
i = int(s)
print(i + 1)  # 124

# String to float
f = float("12.5")
print(f)  # 12.5

# Boolean to int
print(int(True))   # 1
print(int(False))  # 0

"""
❗Invalid Conversion (Error Case):
python
Copy
Edit
# Not a valid number string
s = "abc"
# i = int(s)  # ❌ ValueError: invalid literal for int()
"""