# ---------- Method 1: Simple Recursive Function ----------
def print_1_to_n_simple(n):
    """Print numbers from 1 to n using recursion."""
    if n == 0:  # Base case: stop when n = 0
        return
    print_1_to_n_simple(n - 1)  # Recursive call (go smaller first)
    print(n, end=" ")           # Print while unwinding recursion


# ---------- Method 2: Tail Recursion (start to end) ----------
def print_1_to_n_tail(n, current=1):
    """Print numbers from 1 to n using recursion with a current pointer."""
    if current > n:  # Base case: stop when current > n
        return
    print(current, end=" ")
    print_1_to_n_tail(n, current + 1)  # Move to next


# ---------- Driver Code to Test ----------
test_values = [5, 1, 10]

for val in test_values:
    print(f"\n\nPrinting 1 to {val} (Method 1):")
    print_1_to_n_simple(val)

    print(f"\nPrinting 1 to {val} (Method 2):")
    print_1_to_n_tail(val)



