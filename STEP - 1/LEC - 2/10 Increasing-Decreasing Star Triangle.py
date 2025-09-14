# 🔷 Pattern 10: Increasing-Decreasing Star Triangle

rows = 5

# 🔺 First Half (increasing)
for i in range(1, rows + 1):
    print("*" * i)

# 🔻 Second Half (decreasing)
for i in range(rows - 1, 0, -1):
    print("*" * i)

# Output:
# * 
# **
# ***
# ****
# *****
# ****
# ***
# **
# *