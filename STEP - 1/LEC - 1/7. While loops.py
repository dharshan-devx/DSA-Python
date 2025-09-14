# ================================================
# 🔁 WHILE LOOPS IN PYTHON - DSA VERSION
# ================================================

# -------------------------------------
# 1. Basic while loop with counter
# -------------------------------------
print("🔹 Counting from 1 to 5:")
i = 1
while i <= 5:
    print(i, end=" ")
    i += 1  # don’t forget to increment!
print("\n")

# -------------------------------------
# 2. Infinite loop with break
# -------------------------------------
print("🔹 User input until they type 'exit':")
while True:
    text = input("Type something (or 'exit' to stop): ")
    if text.lower() == 'exit':
        print("Exiting loop!")
        break
    print("You typed:", text)
print()

# -------------------------------------
# 3. Loop until valid input is given
# -------------------------------------
print("🔹 Loop until valid number is entered:")
while True:
    user_input = input("Enter a number between 1 and 10: ")
    if user_input.isdigit():
        num = int(user_input)
        if 1 <= num <= 10:
            print("Thanks! You entered:", num)
            break
    print("Invalid input. Try again.")
print()

# -------------------------------------
# 4. Use of continue
# -------------------------------------
print("🔹 Skipping odd numbers from 1 to 10:")
n = 1
while n <= 10:
    if n % 2 != 0:
        n += 1
        continue  # skip the rest of the loop for odd numbers
    print(n, end=" ")
    n += 1
print("\n")

# -------------------------------------
# 5. DSA-style Mini Examples
# -------------------------------------

# 🔸 Sum of digits of a number
print("🔹 Sum of digits of a number:")
num = int(input("Enter a number: "))
sum_digits = 0
temp = num
while temp > 0:
    sum_digits += temp % 10
    temp //= 10
print(f"Sum of digits of {num} is {sum_digits}")

# 🔸 Count number of digits
print("\n🔹 Count number of digits:")
num = int(input("Enter another number: "))
count = 0
temp = abs(num)  # to handle negatives
while temp > 0:
    count += 1
    temp //= 10
print(f"{num} has {count} digits")

# 🔸 Reverse a number
print("\n🔹 Reverse a number:")
num = int(input("Enter a number to reverse: "))
reverse = 0
temp = abs(num)
while temp > 0:
    digit = temp % 10
    reverse = reverse * 10 + digit
    temp //= 10
# If original number was negative, make result negative
reverse = -reverse if num < 0 else reverse
print(f"Reversed number: {reverse}")
