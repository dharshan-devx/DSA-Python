# ================================================
# 📦 FUNCTIONS IN PYTHON - PASS BY VALUE / REFERENCE
# ================================================

# ------------------------------
# 1. Basic Function Example
# ------------------------------
def greet(name):
    print("Hello,", name)

greet("Dharshan")  # Output: Hello, Dharshan

# ------------------------------
# 2. Function with Return
# ------------------------------
def add(a, b):
    return a + b

result = add(5, 10)
print("Sum is:", result)  # Output: Sum is: 15

# ------------------------------
# 3. Pass by Value? (Immutable types)
# ------------------------------

def modify_num(n):
    print("Inside function before change:", n)
    n += 10  # This creates a new object internally
    print("Inside function after change:", n)

x = 20
modify_num(x)
print("Outside function:", x)  # Still 20 — int is immutable

# ------------------------------
# 4. Pass by Reference? (Mutable types)
# ------------------------------

def modify_list(lst):
    print("Inside function before change:", lst)
    lst.append(100)  # This modifies the original list
    print("Inside function after change:", lst)

my_list = [1, 2, 3]
modify_list(my_list)
print("Outside function:", my_list)  # List is modified!

# ------------------------------
# 5. What if you reassign the list inside?
# ------------------------------

def reassign_list(lst):
    print("Before reassignment:", lst)
    lst = [0, 0, 0]  # New list assigned, doesn't affect original
    print("After reassignment:", lst)

my_other_list = [9, 8, 7]
reassign_list(my_other_list)
print("Outside after reassignment:", my_other_list)  # Unchanged

# ------------------------------
# 6. Real DSA Use Case: Swapping Elements
# ------------------------------

def swap_elements(arr, i, j):
    arr[i], arr[j] = arr[j], arr[i]

nums = [10, 20, 30]
swap_elements(nums, 0, 2)
print("After swap:", nums)  # [30, 20, 10]

# ------------------------------
# 7. Strings behave like numbers (Immutable)
# ------------------------------

def modify_string(s):
    print("Inside function:", s)
    s = s.upper()  # Returns new string
    print("Modified inside:", s)

original = "dharshan"
modify_string(original)
print("Outside function:", original)  # Still "dharshan"
