import math

# ----------------------------------------
# Function to print all divisors of a number
# Optimized to O(sqrt(n))
# ----------------------------------------

def print_divisors(n):
    # Use a set to store divisors (to avoid duplicates)
    divisors = set()

    # Loop from 1 to square root of n
    for i in range(1, int(math.sqrt(n)) + 1):
        if n % i == 0:  # If i is a divisor
            divisors.add(i)         # i is a divisor
            divisors.add(n // i)    # n // i is also a divisor

    # Convert to sorted list
    sorted_divisors = sorted(divisors)

    # Print result
    print(f"\nDivisors of {n} are: {sorted_divisors}")
    return sorted_divisors


# ----------------------------------------
# Driver Code
# ----------------------------------------

test_numbers = [1, 10, 28, 36, 97]

for num in test_numbers:
    print_divisors(num)
