# -------------------------------------------------------
# Check if a Number is a Palindrome - All Methods in One
# -------------------------------------------------------

# ---------- Method 1: Math Based Approach ----------
def is_palindrome_math(n):
    if n < 0:
        return False  # Negative numbers are never palindromes

    original = n  # Store original number
    rev = 0       # Variable to build reversed number

    while n > 0:
        digit = n % 10         # Get the last digit
        rev = rev * 10 + digit # Add to reversed number
        n = n // 10            # Remove the last digit

    return rev == original  # If reversed equals original → it's a palindrome


# ---------- Method 2: String Based Approach ----------
def is_palindrome_str(n):
    n_str = str(n)
    return n_str == n_str[::-1]  # Compare with reversed string


# ---------- Driver Code to Test ----------
test_numbers = [121, -121, 12321, 123, 0, 1, 22, 1001, 1234321]

for number in test_numbers:
    print(f"\nChecking: {number}")
    print("Palindrome (Math)?", is_palindrome_math(number))
    print("Palindrome (Str) ? ", is_palindrome_str(number))
