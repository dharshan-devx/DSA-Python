# 🔷 Pattern 9: Diamond of Stars

rows = 5

# 🔺 Upper Pyramid
for i in range(1, rows + 1):
    print(" " * (rows - i), end="")        # Leading spaces
    print("*" * (2 * i - 1))               # Stars

# 🔻 Lower Inverted Pyramid
for i in range(rows - 1, 0, -1):
    print(" " * (rows - i), end="")        # Leading spaces
    print("*" * (2 * i - 1))               # Stars
    
# Output:
#    *
#   ***
#  *****
# *******
#*********
# *******
#  *****
#   ***
#    *
