# ==============================
# 🚦 Simple If-Else Statement
# ==============================

num = int(input("Enter a number: "))

# Check if number is positive, negative, or zero
if num > 0:
    print("It's a positive number.")
elif num < 0:
    print("It's a negative number.")
else:
    print("It's zero.")

# ==============================
# ✅ Check Even or Odd
# ==============================

if num % 2 == 0:
    print("It's even.")
else:
    print("It's odd.")

# ==============================
# 🧠 Nested If Statements
# ==============================

# Let's say we check if the number is positive, and if it is, check if it's > 100
if num > 0:
    print("Positive number")
    if num > 100:
        print("Also, it's greater than 100.")
    else:
        print("But it's 100 or less.")
else:
    print("Number is not positive.")

# ==============================
# 💡 Multiple Conditions (using and/or/not)
# ==============================

age = int(input("Enter your age: "))

# Check if person is eligible for college discount (age between 18 and 25)
if age >= 18 and age <= 25:
    print("You are eligible for college discount!")
else:
    print("Sorry, not eligible.")

# Using OR
if age < 18 or age > 60:
    print("You get a special discount.")
else:
    print("No special discount.")

# Using NOT
is_student = input("Are you a student? (yes/no): ")

if not is_student.lower() == "yes":
    print("You are not a student.")
else:
    print("Cool! You're a student.")

# ==============================
# 🪜 Ladder of Conditions (elif chain)
# ==============================

marks = int(input("Enter your marks out of 100: "))

if marks >= 90:
    print("Grade: A+")
elif marks >= 75:
    print("Grade: A")
elif marks >= 60:
    print("Grade: B")
elif marks >= 40:
    print("Grade: C")
else:
    print("Grade: F (Fail)")
