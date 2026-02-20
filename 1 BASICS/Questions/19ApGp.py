# Total number of terms
n = 10

# --- AP Section (3n - 1) ---
print("AP Series (3n - 1):")
for i in range(1, n + 1, 1):   # i = 1 to n
    term = 3 * i - 1
    print(term, end=" ")

print()  # new line after AP

# --- GP Section (a * r^(n-1)) ---
a = 1   # first term
r = 3   # common ratio

print("\nGP Series (a * r^(n-1)):")
for i in range(0, n, 1):       # i = 0 to n-1
    term = a * (r ** i)
    print(term, end=" ")
