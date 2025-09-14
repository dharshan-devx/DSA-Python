# --------------------------------------------
# Reverse a Number in Python (All Methods)
# --------------------------------------------

# ---------- Method 1: Using Mathematics ----------
def reverse_number_math(n):
    is_negative = n < 0  # Check if number is negative
    n = abs(n)           # Work with positive version for now
    rev = 0              # Variable to build reversed number

    while n > 0:
        digit = n % 10         # Get the last digit
        rev = rev * 10 + digit # Append digit to rev
        n = n // 10            # Remove the last digit from n

    return -rev if is_negative else rev  # Add back the sign if negative


# ---------- Method 2: Using String Slicing ----------
def reverse_number_str(n):
    is_negative = n < 0
    reversed_str = str(abs(n))[::-1]  # Convert to str and reverse using slicing
    reversed_num = int(reversed_str) # Convert back to int
    return -reversed_num if is_negative else reversed_num


# ---------- Driver Code to Test ----------
test_numbers = [1234, -4567, 1000, 0, 1, -10]

for number in test_numbers:
    print(f"\nOriginal number: {number}")
    print("Reversed (Math):", reverse_number_math(number))
    print("Reversed (Str) :", reverse_number_str(number))
