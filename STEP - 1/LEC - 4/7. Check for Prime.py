import math

# -----------------------------
# Function to check if a number is prime
# -----------------------------
def is_prime(n):
    # Base cases:
    if n <= 1:
        # 0 and 1 are NOT prime
        return False
    if n == 2:
        # 2 is the smallest and only even prime number
        return True
    if n % 2 == 0:
        # Even numbers greater than 2 are not prime
        return False

    # Check from 3 to √n with step of 2 (skip even numbers)
    for i in range(3, int(math.sqrt(n)) + 1, 2):
        if n % i == 0:
            # If n is divisible by i, it is not prime
            return False

    # If no divisor found, it's a prime
    return True


# -----------------------------
# Driver Code to test the function
# -----------------------------

test_numbers = [1, 2, 3, 4, 5, 17, 20, 23, 97, 100]

for number in test_numbers:
    result = "Prime" if is_prime(number) else "Not Prime"
    print(f"{number}: {result}")
