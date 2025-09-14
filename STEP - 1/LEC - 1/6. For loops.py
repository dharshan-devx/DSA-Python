# =============================================
# 🔁 FOR LOOPS IN PYTHON - MASTER TEMPLATE
# =============================================

# ------------------------------
# 1. Loop using range(start, end)
# ------------------------------

# Prints numbers from 0 to 4
print("🔹 Loop from 0 to 4:")
for i in range(5):  # default start=0, end=5 (not included)
    print(i, end=" ")
print("\n")

# Prints numbers from 1 to 5
print("🔹 Loop from 1 to 5:")
for i in range(1, 6):
    print(i, end=" ")
print("\n")

# Prints even numbers from 2 to 10
print("🔹 Even numbers from 2 to 10:")
for i in range(2, 11, 2):  # step = 2
    print(i, end=" ")
print("\n")

# ------------------------------
# 2. Loop through a list (array)
# ------------------------------

arr = [10, 20, 30, 40, 50]
print("🔹 Elements in array:")
for num in arr:
    print(num, end=" ")
print("\n")

# With index
print("🔹 Elements with index:")
for idx in range(len(arr)):
    print(f"Index {idx} => {arr[idx]}")
print()

# ------------------------------
# 3. Loop through a string
# ------------------------------

name = "Dharshan"
print("🔹 Characters in string:")
for ch in name:
    print(ch, end=" ")
print("\n")

# ------------------------------
# 4. Nested For Loop (Matrix / Pattern)
# ------------------------------

print("🔹 Nested loop - 3x3 grid:")
for i in range(3):
    for j in range(3):
        print(f"({i},{j})", end=" ")
    print()  # new line after each row
print()

# ------------------------------
# 5. Loop with break and continue
# ------------------------------

print("🔹 Loop with break:")
for i in range(10):
    if i == 5:
        print("Breaking at 5")
        break
    print(i, end=" ")
print("\n")

print("🔹 Loop with continue:")
for i in range(6):
    if i == 3:
        print("Skipping 3")
        continue
    print(i, end=" ")
print("\n")

# ------------------------------
# 6. DSA-style Examples
# ------------------------------

# Sum of all elements in array
total = 0
for num in arr:
    total += num
print("🔹 Sum of array:", total)

# Count vowels in string
vowel_count = 0
for ch in name.lower():
    if ch in "aeiou":
        vowel_count += 1
print("🔹 Vowels in name:", vowel_count)

# Print all even numbers from 1 to 20
print("🔹 Even numbers from 1 to 20:")
for i in range(1, 21):
    if i % 2 == 0:
        print(i, end=" ")
print("\n")

# Reverse print using loop
print("🔹 Reverse print from 5 to 1:")
for i in range(5, 0, -1):
    print(i, end=" ")
print()
