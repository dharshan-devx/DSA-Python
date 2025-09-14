# ==============================
# 🧠 Primitive Data Types
# ==============================

# Integer
age = 21
print("Integer:", age, type(age))  # type() tells you the data type

# Float
price = 99.99
print("Float:", price, type(price))

# Boolean
is_valid = True
print("Boolean:", is_valid, type(is_valid))

# String
name = "Dharshan"
print("String:", name, type(name))

# ==============================
# 🧠 Collection Data Types
# ==============================

# List - mutable, ordered, can contain duplicates
fruits = ["apple", "banana", "cherry"]
print("List:", fruits, type(fruits))
fruits.append("orange")  # adds new element
print("Updated List:", fruits)

# Tuple - immutable, ordered, can contain duplicates
coordinates = (10, 20)
print("Tuple:", coordinates, type(coordinates))
# coordinates[0] = 100  # ❌ will raise error (immutable)

# Set - unordered, no duplicates
unique_numbers = {1, 2, 3, 2, 1}
print("Set (duplicates auto removed):", unique_numbers, type(unique_numbers))
unique_numbers.add(5)
print("Updated Set:", unique_numbers)

# Dictionary - key-value pairs, unordered (as of older Python versions)
person = {
    "name": "Dharshan",
    "age": 21,
    "is_student": True
}
print("Dictionary:", person, type(person))
print("Accessing key 'name':", person["name"])

# ==============================
# 🔁 Type Conversion
# ==============================

num_str = "123"
num_int = int(num_str)  # converting string to int
print("Converted '123' to:", num_int, type(num_int))

float_num = 45.67
int_num = int(float_num)  # float to int (drops decimal)
print("Float to Int:", int_num)

# ==============================
# 🔍 Some Useful Built-in Functions
# ==============================

print("Length of fruits list:", len(fruits))     # length of list
print("Max of set:", max(unique_numbers))        # maximum value
print("Min of tuple:", min(coordinates))         # minimum value
print("Sum of set:", sum(unique_numbers))        # sum of values

# ==============================
# 💥 Bonus: Dynamic Typing Example
# ==============================

x = 10        # int
x = "Ten"     # now string
x = [10, 20]  # now list
print("Python is dynamically typed. Current x:", x, type(x))
