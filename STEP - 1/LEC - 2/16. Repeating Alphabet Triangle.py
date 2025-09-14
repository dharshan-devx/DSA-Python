# 🔷 Pattern 16: Repeating Alphabet Triangle

rows = 5

for i in range(1, rows + 1):
    ch = chr(64 + i)  # A = 65, so we use 64 + i
    print(ch * i)
# Output:
# A
# BB
# CCC
# DDDD
# EEEEEE