# 🔷 Pattern 7: Centered Pyramid of Stars

rows = 5

# Outer loop → from 1 to 5
for i in range(1, rows + 1):
    # Print spaces: (rows - i)
    print(" " * (rows - i), end="")
    
    # Print stars: (2*i - 1) stars
    print("*" * (2 * i - 1))

# Output:
#     *
#    ***
#   *****
#  *******
# *********