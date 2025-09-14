# =========================================
# ⚡ SWITCH STATEMENT IN PYTHON - 3 WAYS
# =========================================

# PROBLEM: Given a number from 1 to 7, print the day of the week.
# We'll solve this using:
# 1. if-elif-else
# 2. dictionary-as-switch
# 3. match-case (Python 3.10+ only)

# Ask user to input a number (1 to 7)
day = int(input("Enter a number (1-7) to get the day of the week: "))

# =========================================
# ✅ 1. Using IF-ELIF-ELSE (Old School Classic)
# =========================================
print("\n🔹 Using if-elif-else:")
if day == 1:
    print("Monday")
elif day == 2:
    print("Tuesday")
elif day == 3:
    print("Wednesday")
elif day == 4:
    print("Thursday")
elif day == 5:
    print("Friday")
elif day == 6:
    print("Saturday")
elif day == 7:
    print("Sunday")
else:
    print("Invalid day number!")

# =========================================
# ✅ 2. Using Dictionary (Smart Pythonic Hack)
# =========================================
print("\n🔹 Using dictionary as switch:")

# Dictionary maps number to day names
day_switch = {
    1: "Monday",
    2: "Tuesday",
    3: "Wednesday",
    4: "Thursday",
    5: "Friday",
    6: "Saturday",
    7: "Sunday"
}

# Use get() with default value for invalid keys
print(day_switch.get(day, "Invalid day number!"))

# =========================================
# ✅ 3. Using match-case (Python 3.10+ ONLY)
# =========================================
print("\n🔹 Using match-case statement (requires Python 3.10+):")

try:
    match day:
        case 1:
            print("Monday")
        case 2:
            print("Tuesday")
        case 3:
            print("Wednesday")
        case 4:
            print("Thursday")
        case 5:
            print("Friday")
        case 6:
            print("Saturday")
        case 7:
            print("Sunday")
        case _:
            print("Invalid day number!")
except SyntaxError:
    print("match-case is not supported in your Python version.")
