# Pattern 22: Number Layer Square

n = 4  # The highest number in the pattern

size = 2 * n - 1  # Total rows/columns

for i in range(size):
    for j in range(size):
        # Minimum distance from border determines the number
        min_dist = min(i, j, size - 1 - i, size - 1 - j)
        print(n - min_dist, end="")
    print()
