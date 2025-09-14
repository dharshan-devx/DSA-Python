# --------------------------------------------
# Count the Number of Digits in a Given Number
# --------------------------------------------

import math

# -------- Method 1: Using String Conversion --------
def count_digits_string(n):
    # Convert the number to a string and return its length
    return len(str(n))


# -------- Method 2: Using Math Division --------
def count_digits_math(n):
    if n == 0:
        return 1  # Special case: 0 has one digit
    count = 0
    while n > 0:
        n = n // 10  # Remove the last digit
        count += 1   # Increase count for each digit
    return count


# -------- Method 3: Using log10 --------
def count_digits_log(n):
    if n == 0:
        return 1  # log10(0) is undefined, so handle separately
    return math.floor(math.log10(n)) + 1


# -------- Driver Code --------
numbers_to_test = [0, 7, 123, 456789, 1000000000]

for num in numbers_to_test:
    print(f"\nNumber: {num}")
    print("Method 1 (String):", count_digits_string(num))
    print("Method 2 (Math):", count_digits_math(num))
    print("Method 3 (Log):", count_digits_log(num))
