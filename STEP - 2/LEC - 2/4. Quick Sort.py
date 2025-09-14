# quick_sort.py
# -------------------------------------------------------
# Topic: Quick Sort Algorithm
# Description: Sort an array using the Quick Sort method,
# which is a divide-and-conquer algorithm.
# Time Complexity:
#    Average: O(N log N)
#    Worst (already sorted / bad pivot): O(N^2)
# Space Complexity: O(log N) due to recursion stack
# Stable Sort: No
# -------------------------------------------------------

def partition(arr, low, high):
    """
    Partition the array around the pivot (chosen as arr[low]).
    Elements smaller than pivot go to the left,
    elements greater go to the right.
    
    Parameters:
    arr (list): The array to partition
    low (int): Starting index of the range
    high (int): Ending index of the range
    
    Returns:
    int: The partition index where pivot ends up
    """
    pivot = arr[low]  # choose the first element as pivot
    i = low + 1
    j = high

    while True:
        # Move i forward until an element > pivot is found
        while i <= high and arr[i] <= pivot:
            i += 1
        # Move j backward until an element < pivot is found
        while arr[j] > pivot:
            j -= 1
        # If pointers cross, break
        if i > j:
            break
        # Swap elements at i and j
        arr[i], arr[j] = arr[j], arr[i]

    # Place pivot in the correct position
    arr[low], arr[j] = arr[j], arr[low]
    return j

def quick_sort(arr, low, high):
    """
    Recursively apply Quick Sort on the array.
    
    Parameters:
    arr (list): Array to sort
    low (int): Starting index of the current subarray
    high (int): Ending index of the current subarray
    """
    if low < high:
        # Partition the array and get pivot index
        pi = partition(arr, low, high)

        # Recursively sort elements before and after partition
        quick_sort(arr, low, pi - 1)
        quick_sort(arr, pi + 1, high)

# -------------------------------------------------------
# Example usage and testing
# -------------------------------------------------------
if __name__ == "__main__":
    arr1 = [4, 1, 7, 9, 3]
    print("Original Array:", arr1)

    quick_sort(arr1, 0, len(arr1) - 1)
    print("Sorted Array (Quick Sort):", arr1)

    arr2 = [4, 6, 2, 5, 7, 9, 1, 3]
    print("\nOriginal Array:", arr2)

    quick_sort(arr2, 0, len(arr2) - 1)
    print("Sorted Array (Quick Sort):", arr2)
# -------------------------------------------------------

