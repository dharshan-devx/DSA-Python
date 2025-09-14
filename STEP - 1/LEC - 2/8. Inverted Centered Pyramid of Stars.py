# 🔷 Pattern 8: Inverted Centered Pyramid of Stars

rows = 5

# Outer loop → from 5 to 1
for i in range(rows, 0, -1):
    # Print spaces: (rows - i)
    print(" " * (rows - i), end="")
    
    # Print stars: (2*i - 1)
    print("*" * (2 * i - 1))
    
# Output:
# *********
#  *******
#   *****
#    ***
#     *