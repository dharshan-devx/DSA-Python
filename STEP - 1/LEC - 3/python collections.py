# ---------------------------------------
# PYTHON COLLECTIONS MODULE - FULL GUIDE
# ---------------------------------------

from collections import deque, Counter, defaultdict, OrderedDict, namedtuple, ChainMap

# 1. DEQUE - Double-ended Queue (fast appends and pops from both ends)
print("\n--- 1. DEQUE ---")

dq = deque()

dq.append(1)          # Add to right
dq.appendleft(2)      # Add to left
dq.append(3)
dq.appendleft(4)

print("Deque after appends:", dq)

dq.pop()              # Remove from right
dq.popleft()          # Remove from left

print("Deque after pops:", dq)

# Why it's useful in DSA:
# - Sliding window problems
# - Queue-based BFS
# - Efficient operations from both ends (O(1) time)

# --------------------------------------------------

# 2. COUNTER - Frequency count of elements
print("\n--- 2. COUNTER ---")

s = "mississippi"
freq = Counter(s)  # Count each character

print("Character frequencies:", freq)
print("Count of 'i':", freq['i'])

# You can also use Counter on a list of numbers
nums = [1, 2, 2, 3, 3, 3]
count_nums = Counter(nums)
print("Num frequencies:", count_nums)

# --------------------------------------------------

# 3. DEFAULTDICT - Automatically handles missing keys
print("\n--- 3. DEFAULTDICT ---")

dd = defaultdict(int)  # Every missing key gets a default value of 0
dd['apple'] += 1       # Doesn't throw KeyError

print("DefaultDict with int default:", dd)

# Use case in DSA:
# - Graph adjacency lists
# - Frequency maps
# - Grouping values under keys

# Another example: list default
dd_list = defaultdict(list)
dd_list['group'].append(5)
dd_list['group'].append(10)
print("DefaultDict with list default:", dd_list)

# --------------------------------------------------

# 4. ORDEREDDICT - Remembers insertion order (now dict does too in Python 3.7+)
print("\n--- 4. ORDEREDDICT ---")

od = OrderedDict()
od['first'] = 1
od['second'] = 2
od['third'] = 3

print("OrderedDict:", od)

# If you reinsert a key, it keeps its position
od['second'] = 5
print("Updated OrderedDict:", od)

# --------------------------------------------------

# 5. NAMEDTUPLE - Tuple with named fields (like a lightweight class)
print("\n--- 5. NAMEDTUPLE ---")

Point = namedtuple('Point', ['x', 'y'])

p1 = Point(10, 20)
print("Point x:", p1.x)
print("Point y:", p1.y)

# Use case in DSA:
# - Grid problems (coordinates)
# - Clean code for structured data

# --------------------------------------------------

# 6. CHAINMAP - Combines multiple dicts into one view
print("\n--- 6. CHAINMAP ---")

dict1 = {'a': 1, 'b': 2}
dict2 = {'b': 10, 'c': 3}
combined = ChainMap(dict1, dict2)

print("Combined ChainMap:", combined)
print("Value of 'b':", combined['b'])  # Looks in dict1 first, then dict2
print("Value of 'c':", combined['c'])

# Use case in DSA:
# - Merging configs
# - Variable scopes
