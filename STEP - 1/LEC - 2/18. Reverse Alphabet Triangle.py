# Pattern 18: Reverse Alphabet Triangle

n = 5  # Number of rows

for i in range(n):
    # Print leading spaces
    print(" " * (n - i - 1), end="")

    # Print increasing letters starting from (E - i)
    for j in range(i + 1):
        print(chr(ord('E') - i + j), end=" ")

    # Newline
    print()
# Output:



#    E
#   D E
#  C D E
# B C D E
#A B C D E
