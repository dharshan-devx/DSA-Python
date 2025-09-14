# -------------------------------------------------------
# Armstrong Number Checker
# -------------------------------------------------------

def is_armstrong(number):
    # Step 1: Convert number to string to count digits
    num_str = str(number)
    num_digits = len(num_str)  # Total number of digits

    # Step 2: Compute the sum of each digit raised to the power of num_digits
    sum_of_powers = 0
    for digit in num_str:
        sum_of_powers += int(digit) ** num_digits  # Convert digit back to int and raise to power

    # Step 3: Compare the sum with original number
    return sum_of_powers == number


# -------------------------------------------------------
# Bonus: Print All Armstrong Numbers in a Range
# -------------------------------------------------------
def armstrong_in_range(start, end):
    print(f"\nArmstrong Numbers from {start} to {end}:")
    for num in range(start, end + 1):
        if is_armstrong(num):
            print(num, end=' ')
    print()  # For clean output formatting


# -------------------------------------------------------
# Driver Code to Test
# -------------------------------------------------------
test_cases = [153, 370, 9474, 407, 1634, 123, 0, 1, 10]

print("🧪 Armstrong Number Checker:\n")
for num in test_cases:
    result = is_armstrong(num)
    print(f"{num} → {'✅ Armstrong' if result else '❌ Not Armstrong'}")

# Print Armstrong numbers up to 10000
armstrong_in_range(1, 10000)
