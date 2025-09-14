# 🔷 Pattern 12: Number Pyramid with Mirror

rows = 4

for i in range(1, rows + 1):
    # Ascending numbers
    for j in range(1, i + 1):
        print(j, end="")
    
    # Spaces (2*(rows - i))
    print(" " * (2 * (rows - i)), end="")

    # Descending numbers
    for j in range(i, 0, -1):
        print(j, end="")
    
    print()
# Output:
# 1      1
# 12    21
# 123  321
# 1234321