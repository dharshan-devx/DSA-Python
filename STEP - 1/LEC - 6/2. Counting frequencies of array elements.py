# Counting Frequencies of Array Elements in Python
# -------------------------------------------------------
# Problem: Given an array, count the frequency of each element.

# Example 1:
# Input: arr = [10, 5, 10, 15, 10, 5]
# Output:
#   10 3
#   5  2
#   15 1
#
# Example 2:
# Input: arr = [2, 2, 3, 4, 4, 2]
# Output:
#   2 3
#   3 1
#   4 2
# -------------------------------------------------------

# -------------------------------------------------------
# ✅ Solution 1: Brute Force (using two loops + visited array)
# Time Complexity: O(N^2)
# Space Complexity: O(N)
# -------------------------------------------------------

def countFreq_bruteforce(arr):
    n = len(arr)
    visited = [False] * n   # keeps track of already counted elements
    
    for i in range(n):
        if visited[i]:   # skip if already counted
            continue
        count = 1
        for j in range(i + 1, n):
            if arr[i] == arr[j]:
                visited[j] = True
                count += 1
        print(arr[i], count)


# -------------------------------------------------------
# ✅ Solution 2: Optimized (using Hash Map / Dictionary)
# Time Complexity: O(N)
# Space Complexity: O(N)
# -------------------------------------------------------

def countFreq_dict(arr):
    freq = {}   # empty dictionary
    
    for num in arr:
        if num in freq:
            freq[num] += 1
        else:
            freq[num] = 1
    
    for key, value in freq.items():
        print(key, value)


# -------------------------------------------------------
# Driver Code (Test the functions)
# -------------------------------------------------------

arr1 = [10, 5, 10, 15, 10, 5]
print("Brute Force Solution:")
countFreq_bruteforce(arr1)

print("\nDictionary Solution:")
countFreq_dict(arr1)
