# 🔷 Pattern 6: Inverted Number Triangle

rows = 5  # Total rows

# Outer loop → from 5 to 1
for i in range(rows, 0, -1):
    # Inner loop → print numbers from 1 to i
    for j in range(1, i + 1):
        print(j, end="")
    print()  # Newline
# Output:
# 12345
# 1234
# 123
# 12
# 1