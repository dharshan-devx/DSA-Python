# Pattern 17: Alphabet Pyramid (ABA Style)

n = 4  # Number of rows

for i in range(n):
    # Print leading spaces
    print(" " * (n - i - 1), end="")

    # Print ascending characters
    for j in range(i + 1):
        print(chr(ord('A') + j), end="")

    # Print descending characters
    for j in range(i - 1, -1, -1):
        print(chr(ord('A') + j), end="")

    # Newline after each row
    print()
# Output:

#    A
#   ABA
#  ABCBA
# ABCDCBA
