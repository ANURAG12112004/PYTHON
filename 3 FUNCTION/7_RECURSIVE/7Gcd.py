def gcd(a, b):
    if b == 0:
        return a  # Base case: GCD of a and 0 is a
    return gcd(b, a % b)  # Recursive call: gcd of b and remainder of a divided by b

num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))
print(f"GCD of {num1} and {num2} is: {gcd(num1, num2)}")
