def tower_of_hanoi(n, source, target, auxiliary):
    if n == 1:
        print(f"Move disk 1 from {source} to {target}")  # Base case: one disk
        return
    tower_of_hanoi(n - 1, source, auxiliary, target)  # Move n-1 disks from source to auxiliary
    print(f"Move disk {n} from {source} to {target}")  # Move the nth disk to target
    tower_of_hanoi(n - 1, auxiliary, target, source)  # Move n-1 disks from auxiliary to target

num_disks = int(input("Enter the number of disks: "))
tower_of_hanoi(num_disks, 'A', 'C', 'B')  # A = source, C = target, B = auxiliary
