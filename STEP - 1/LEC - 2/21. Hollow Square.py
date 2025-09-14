# Pattern 21: Hollow Square

n = 5

for i in range(n):
    for j in range(n):
        # Print star at borders
        if i == 0 or i == n - 1 or j == 0 or j == n - 1:
            print("*", end="")
        else:
            print(" ", end="")
    print()
