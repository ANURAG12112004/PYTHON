def is_prime(n, divisor=2):
    if n <= 2:  # Base case: 1 is not prime, 2 is prime
        return n == 2
    if n % divisor == 0:
        return False  # Found a divisor, so it's not prime
    if divisor * divisor > n:
        return True  # No divisors found, so it's prime
    return is_prime(n, divisor + 1)  # Recursively check next divisor

num = int(input("Enter a number to check if it's prime: "))
print(f"{num} is prime:", is_prime(num))
