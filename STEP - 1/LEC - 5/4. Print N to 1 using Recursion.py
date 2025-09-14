# ---------- Method 1: Simple Recursive Function ----------
def print_n_to_1_simple(n):
    """Print numbers from n down to 1 using recursion."""
    if n == 0:  # Base case: stop when n = 0
        return
    print(n, end=" ")          # Print first
    print_n_to_1_simple(n - 1) # Recursive call (go smaller)


# ---------- Method 2: Tail Recursion with current pointer ----------
def print_n_to_1_tail(n, current=None):
    """Print numbers from n down to 1 using recursion with a current pointer."""
    if current is None:
        current = n  # Initialize current with n
    if current == 0: # Base case
        return
    print(current, end=" ")
    print_n_to_1_tail(n, current - 1)  # Decrease current


# ---------- Driver Code to Test ----------
test_values = [5, 1, 10]

for val in test_values:
    print(f"\n\nPrinting {val} to 1 (Method 1):")
    print_n_to_1_simple(val)

    print(f"\nPrinting {val} to 1 (Method 2):")
    print_n_to_1_tail(val)
