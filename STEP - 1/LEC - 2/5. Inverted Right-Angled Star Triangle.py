# 🔷 Pattern 5: Inverted Right-Angled Star Triangle

rows = 5  # Total rows

# Outer loop → starts from 5 to 1
for i in range(rows, 0, -1):
    # Inner loop → prints i stars
    for j in range(i):
        print("*", end="")
    print()  # Move to next line

# Output:
# *****
# ****
# ***
# **
# *