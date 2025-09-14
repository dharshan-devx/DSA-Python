# -------------------------------------------------------------
# GCD / HCF of Two Numbers (Brute Force + Euclidean Algorithm)
# -------------------------------------------------------------

# ---------- Method 1: Brute Force ----------
def gcd_brute_force(a, b):
    min_num = min(a, b)  # We'll start checking from the smaller number
    for i in range(min_num, 0, -1):  # Go backwards to find the highest one
        if a % i == 0 and b % i == 0:
            return i  # First one found is the GCD


# ---------- Method 2: Euclidean Algorithm ----------
def gcd_euclidean(a, b):
    while b != 0:
        a, b = b, a % b  # Apply Euclidean formula repeatedly
    return a  # When b becomes 0, a is the GCD


# ---------- Bonus: Using Python's Built-in Function ----------
import math
def gcd_builtin(a, b):
    return math.gcd(a, b)


# ---------- Driver Code to Test ----------
test_cases = [
    (20, 28),
    (100, 10),
    (36, 60),
    (17, 29),     # Prime numbers → GCD = 1
    (0, 10),      # Edge case
    (42, 0),      # Edge case
    (0, 0),       # Weird edge case
]

for a, b in test_cases:
    print(f"\nGCD of {a} and {b}:")
    print("Brute Force    :", gcd_brute_force(a, b) if a and b else max(a, b))
    print("Euclidean Algo :", gcd_euclidean(a, b))
    print("Python Builtin :", gcd_builtin(a, b))
