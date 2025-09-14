# -------------------------------
# PYTHON STL - DSA FRIENDLY GUIDE
# -------------------------------

# 1. LIST - Python's dynamic array
print("\n--- LIST ---")
arr = [10, 20, 30]  # Create a list with 3 elements

arr.append(40)  # Add 40 to the end
arr.insert(1, 15)  # Insert 15 at index 1
arr.remove(20)  # Remove the value 20 from list
arr.sort()  # Sort the list in ascending order
arr.reverse()  # Reverse the list
print("List:", arr)

# List comprehension - very common in DSA
squares = [i*i for i in range(1, 6)]  # Creates [1, 4, 9, 16, 25]
print("Squares:", squares)

# --------------------------

# 2. TUPLE - Immutable list
print("\n--- TUPLE ---")
t = (1, 2, 3)
# t[0] = 10  # ❌ Error: Tuples are immutable
print("Tuple:", t)

# Tuples are useful as keys in dictionaries or elements in sets
pair = (2, 5)
print("Hashable Pair (for dict/set keys):", pair)

# --------------------------

# 3. SET - Unordered unique collection
print("\n--- SET ---")
s = set()
s.add(10)
s.add(20)
s.add(10)  # Duplicate, won’t be added
print("Set after adding:", s)
s.remove(10)
print("Set after removal:", s)
print("Check 20 in set:", 20 in s)

# --------------------------

# 4. DICTIONARY - Key-value store (HashMap)
print("\n--- DICTIONARY ---")
d = {}
d['apple'] = 2
d['banana'] = 5
print("Value for apple:", d['apple'])

# Iterate through keys and values
for key, value in d.items():
    print("Key:", key, ", Value:", value)

# Check if key exists
if 'banana' in d:
    print("Banana exists!")

# --------------------------

# 5. COLLECTIONS - Advanced data structures
print("\n--- COLLECTIONS ---")
from collections import deque, Counter, defaultdict

# DEQUE - Double-ended queue
dq = deque()
dq.append(1)  # Add at end
dq.appendleft(0)  # Add at beginning
dq.pop()  # Remove from end
dq.popleft()  # Remove from beginning
print("Deque:", dq)

# COUNTER - Frequency counter
c = Counter("aabcccaa")
print("Counter freq:", c)
print("Frequency of 'a':", c['a'])

# DEFAULTDICT - No key errors
dd = defaultdict(int)  # Default value is 0
dd['x'] += 1
print("DefaultDict:", dd)

# --------------------------

# 6. HEAPQ - Min-Heap
print("\n--- HEAP (heapq) ---")
import heapq

min_heap = []
heapq.heappush(min_heap, 5)
heapq.heappush(min_heap, 1)
heapq.heappush(min_heap, 3)
print("Min element:", heapq.heappop(min_heap))  # Always gives smallest

# Max-Heap using negation trick
max_heap = []
heapq.heappush(max_heap, -5)
heapq.heappush(max_heap, -1)
print("Max element:", -heapq.heappop(max_heap))  # Convert back to positive

# --------------------------

# 7. BISECT - Binary search utilities
print("\n--- BISECT ---")
import bisect

arr = [10, 20, 30, 40, 50]
pos = bisect.bisect_left(arr, 30)  # Finds leftmost position for 30
print("Bisect left index of 30:", pos)

bisect.insort(arr, 25)  # Insert 25 while maintaining sorted order
print("Array after insort:", arr)

# --------------------------

# 8. MATH - Math functions
print("\n--- MATH ---")
import math

print("GCD of 20 and 8:", math.gcd(20, 8))
print("Factorial of 5:", math.factorial(5))
print("Is 16 a perfect square?", math.isqrt(16)**2 == 16)

# --------------------------

# 9. ITERTOOLS - Powerful iterators (combinations, permutations, etc.)
print("\n--- ITERTOOLS ---")
import itertools

# Combinations
for comb in itertools.combinations([1, 2, 3], 2):
    print("Combination:", comb)

# Permutations
for perm in itertools.permutations([1, 2, 3], 2):
    print("Permutation:", perm)

# Accumulate (prefix sums)
print("Prefix sums:", list(itertools.accumulate([1, 2, 3, 4])))

# --------------------------
