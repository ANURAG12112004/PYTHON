def count_up_to(n):
    i = 1
    while i <= n:
        yield i
        i = i + 1

gen = count_up_to(5)

for num in gen:
    print(num)  # Output: 1 2 3 4 5
