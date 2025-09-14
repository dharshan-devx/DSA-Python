# ----------------------
# O(1) - Constant Time
# ----------------------
def get_first_element(arr):
    return arr[0]  # One operation, regardless of size

# ----------------------
# O(N) - Linear Time
# ----------------------
def print_all(arr):
    for i in arr:       # Loop runs N times
        print(i)

# ----------------------
# O(N^2) - Quadratic Time
# ----------------------
def print_all_pairs(arr):
    for i in arr:
        for j in arr:
            print(i, j)  # N * N operations

# ----------------------
# O(log N) - Logarithmic Time
# ----------------------
def binary_search(arr, target):
    left, right = 0, len(arr)-1
    while left <= right:  # Each time, search space is halved
        mid = (left + right) // 2
        if arr[mid] == target:
            return True
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return False

# ----------------------
# O(N log N) - Merge Sort Example
# ----------------------
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])     # log N divisions
    right = merge_sort(arr[mid:])    # log N divisions
    return merge(left, right)        # merge takes O(N)

def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):  # O(N)
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result
