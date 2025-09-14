# 🔷 Pattern 3: Incremental Numbers Triangle

rows = 5  # Total rows

# Outer loop → controls row number
for i in range(1, rows + 1):
    # Inner loop → print numbers from 1 to i
    for j in range(1, i + 1):
        print(j, end="")  # Print current number
    print()  # Newline after each row

# Output:
# 1
# 12
# 123
# 1234
# 12345