# Pattern 19: Mirror Hourglass / Double Pyramid

n = 5  # Half of the pattern height

# Upper part
for i in range(n):
    print("*" * (n - i), end="")  # Left stars
    print(" " * (2 * i), end="")  # Middle spaces
    print("*" * (n - i))          # Right stars
    print()

# Lower part
for i in range(n):
    print("*" * (i + 1), end="")         # Left stars
    print(" " * (2 * (n - i - 1)), end="")  # Middle spaces
    print("*" * (i + 1))                 # Right stars
    print()
