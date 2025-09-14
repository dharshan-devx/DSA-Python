# 🔷 Pattern 2: Right-Angled Triangle of Stars

rows = 5  # Number of rows

# Outer loop → from 1 to 5 (row number)
for i in range(1, rows + 1):
    # Inner loop → print 'i' stars in the i-th row
    for j in range(i):
        print("*", end="")  # Print star without newline
    print()  # Newline after each row

# Output:
# *
# **
# ***
# ****
# *****