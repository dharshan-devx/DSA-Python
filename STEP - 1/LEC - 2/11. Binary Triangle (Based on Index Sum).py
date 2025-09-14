# 🔷 Pattern 11: Binary Triangle

rows = 5

for i in range(rows):
    for j in range(i + 1):
        # Print 1 if (i + j) is even, else 0
        print((i + j) % 2, end=" ")
    print()
# Output:

#1
#0 1
#1 0 1
#0 1 0 1
#1 0 1 0 1
