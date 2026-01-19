def main():
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    gcd = find_gcd(a, b)
    lcm = find_lcm(a, b)

    print("GCD =", gcd)
    print("LCM =", lcm)

def find_gcd(a, b):
    x = a
    y = b
    while y != 0:
        temp = y
        y = x % y
        x = temp
    return x

def find_lcm(a, b):
    gcd = find_gcd(a, b)
    lcm = (a * b) // gcd
    return lcm

main()   # just like calling main() in C
