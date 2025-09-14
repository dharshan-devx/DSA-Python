# 🔷 Pattern 4: Repeat Row Number

rows = 5  # Total number of rows

# Outer loop → current row number (1 to 5)
for i in range(1, rows + 1):
    # Inner loop → print the row number 'i' times
    for j in range(i):
        print(i, end="")  # Print row number
    print()  # Newline after each row

# Output:
# 1
# 22
# 333
# 4444
# 55555