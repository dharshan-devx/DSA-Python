# ---------- Method 1: Iterative Approach ----------
def factorial_iterative(x):
    """Factorial using loop"""
    fact = 1
    for i in range(1, x + 1):
        fact *= i
    return fact


# ---------- Method 2: Recursive Approach ----------
def factorial_recursive(x):
    """Factorial using recursion"""
    if x == 0 or x == 1:  # Base case
        return 1
    return x * factorial_recursive(x - 1)  # Recursive case


# ---------- Driver Code to Test ----------
test_values = [0, 1, 3, 5, 7]

for val in test_values:
    print(f"\nX = {val}")
    print("Iterative :", factorial_iterative(val))
    print("Recursive :", factorial_recursive(val))
