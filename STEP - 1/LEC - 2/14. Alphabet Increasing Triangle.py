# 🔷 Pattern 14: Alphabet Increasing Triangle

rows = 5

for i in range(1, rows + 1):
    for j in range(i):
        print(chr(65 + j), end="")  # chr(65) = 'A'
    print()
# Output:
# A
# AB
# ABC
# ABCD
# ABCDE