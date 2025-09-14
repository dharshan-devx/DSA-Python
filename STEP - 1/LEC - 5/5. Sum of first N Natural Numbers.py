# ---------- Method 1: Using Formula ----------
def sum_formula(n):
    """Sum using Gauss formula: n*(n+1)//2"""
    return n * (n + 1) // 2


# ---------- Method 2: Iterative Approach ----------
def sum_iterative(n):
    """Sum using a simple loop"""
    total = 0
    for i in range(1, n + 1):
        total += i
    return total


# ---------- Method 3: Recursive Approach ----------
def sum_recursive(n):
    """Sum using recursion"""
    if n == 0:   # Base case
        return 0
    return n + sum_recursive(n - 1)  # Recursive case


# ---------- Driver Code to Test ----------
test_values = [5, 6, 10, 1, 0]

for val in test_values:
    print(f"\nN = {val}")
    print("Formula   :", sum_formula(val))
    print("Iterative :", sum_iterative(val))
    print("Recursive :", sum_recursive(val))
