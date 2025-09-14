def symmetric_butterfly(N):
    # Upper half
    for i in range(1, N+1):
        # Left stars
        print("*" * i, end="")
        # Spaces
        print(" " * (2*(N-i)), end="")
        # Right stars
        print("*" * i)

    # Lower half
    for i in range(N-1, 0, -1):
        # Left stars
        print("*" * i, end="")
        # Spaces
        print(" " * (2*(N-i)), end="")
        # Right stars
        print("*" * i)

# Example runs
symmetric_butterfly(3)
print()
symmetric_butterfly(6)
