# Find Highest and Lowest Frequency Element in an Array

def highest_lowest_frequency(arr):
    freq = {}

    # Count frequencies
    for num in arr:
        freq[num] = freq.get(num, 0) + 1

    # Initialize with first element
    max_freq = -1
    min_freq = len(arr) + 1
    max_ele = min_ele = None

    # Find highest and lowest frequency elements
    for key, value in freq.items():
        if value > max_freq:
            max_freq = value
            max_ele = key
        if value < min_freq:
            min_freq = value
            min_ele = key

    print("Highest Frequency Element:", max_ele)
    print("Lowest Frequency Element:", min_ele)


# Example usage
arr1 = [10, 5, 10, 15, 10, 5]
arr2 = [2, 2, 3, 4, 4, 2]

highest_lowest_frequency(arr1)
highest_lowest_frequency(arr2)
# -------------------------------------------------------