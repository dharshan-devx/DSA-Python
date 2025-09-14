# ============================================
# 🔥 ARRAYS & STRINGS IN PYTHON - DSA VERSION
# ============================================

# --------------------------------------------
# 🧱 ARRAYS = Python lists (mutable, ordered)
# --------------------------------------------

# Declare an array of integers
arr = [10, 20, 30, 40, 50]

# Access elements by index
print("First element:", arr[0])
print("Last element:", arr[-1])  # negative index = from end

# Modify element
arr[2] = 99
print("After modification:", arr)

# Add elements
arr.append(60)           # adds at end
arr.insert(2, 25)        # insert at index 2
print("After appending and inserting:", arr)

# Remove elements
arr.pop()                # removes last
arr.remove(25)           # removes first occurrence of 25
print("After popping and removing:", arr)

# Loop through array
print("Looping through array:")
for num in arr:
    print(num, end=" ")

# Array length
print("\nLength of array:", len(arr))

# Sorting array
arr.sort()
print("Sorted array:", arr)

# Searching in array
if 99 in arr:
    print("99 is present in the array!")

# --------------------------------------------
# 🧵 STRINGS = Immutable sequences of characters
# --------------------------------------------

# Declare a string
name = "Dharshan"

# Access characters
print("\nFirst character:", name[0])
print("Last character:", name[-1])

# Loop through string
print("Characters in string:")
for ch in name:
    print(ch, end=" ")

# String slicing
print("\nSliced [0:4]:", name[0:4])  # from index 0 to 3
print("Sliced [-4:]:", name[-4:])   # last 4 characters

# String length
print("Length of string:", len(name))

# Concatenation
greeting = "Hello, " + name
print("Greeting:", greeting)

# Changing case
print("Uppercase:", name.upper())
print("Lowercase:", name.lower())

# Replace characters
new_name = name.replace("shan", "Boss")
print("After replace:", new_name)

# Check substrings
if "har" in name:
    print("'har' is in the string!")

# Split and Join
sentence = "Data Structures and Algorithms"
words = sentence.split()   # splits by space
print("Split into words:", words)

joined = "-".join(words)
print("Joined with hyphens:", joined)

# Reverse a string (common DSA task)
reversed_name = name[::-1]
print("Reversed string:", reversed_name)
# ============================================