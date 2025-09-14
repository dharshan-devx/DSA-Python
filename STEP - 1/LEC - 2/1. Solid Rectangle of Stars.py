# 🔷 Pattern 1: Solid Rectangle of Stars (5x5)

rows = 5  # Total rows
cols = 5  # Total columns

# Outer loop → controls the number of rows
for i in range(rows):
    # Inner loop → controls the number of columns (stars in each row)
    for j in range(cols):
        print("*", end="")  # Print star without newline
    print()  # After each row, move to next line

# Output:
# *****
# *****
# *****
# *****
# *****