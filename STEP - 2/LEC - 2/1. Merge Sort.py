# merge_sort.py
# -------------------------------------------------------
# Topic: Merge Sort Algorithm (Python Version)
# Description: Divide and Conquer sorting algorithm that recursively
# splits the array into halves, sorts them, and merges them.
# Time Complexity: O(N log N) in all cases (best, average, worst)
# Space Complexity: O(N) due to temporary arrays used for merging
# -------------------------------------------------------

def merge(arr, low, mid, high):
    """
    Merge two sorted halves of an array into a single sorted range.
    
    Parameters:
    arr (list): The original array to be merged
    low (int): Starting index of the first half
    mid (int): Ending index of the first half
    high (int): Ending index of the second half
    """
    # Temporary array to store merged results
    temp = []
    
    # Pointers for both halves
    left = low        # start of left half
    right = mid + 1   # start of right half

    # Merge elements from both halves in sorted order
    while left <= mid and right <= high:
        if arr[left] <= arr[right]:
            temp.append(arr[left])
            left += 1
        else:
            temp.append(arr[right])
            right += 1

    # If any elements left in the left half, add them
    while left <= mid:
        temp.append(arr[left])
        left += 1

    # If any elements left in the right half, add them
    while right <= high:
        temp.append(arr[right])
        right += 1

    # Copy the merged elements back to the original array
    for i in range(len(temp)):
        arr[low + i] = temp[i]

def merge_sort(arr, low, high):
    """
    Recursively divides the array and sorts it using merge().
    
    Parameters:
    arr (list): The array to sort
    low (int): Starting index of the current subarray
    high (int): Ending index of the current subarray
    """
    # Base case: single element is already sorted
    if low >= high:
        return
    
    # Find the middle index
    mid = (low + high) // 2
    
    # Recursively sort the left half
    merge_sort(arr, low, mid)
    
    # Recursively sort the right half
    merge_sort(arr, mid + 1, high)
    
    # Merge the sorted halves
    merge(arr, low, mid, high)

# -------------------------------------------------------
# Example usage and testing
# -------------------------------------------------------
if __name__ == "__main__":
    arr = [4, 2, 1, 6, 7]
    print("Original Array:", arr)
    
    merge_sort(arr, 0, len(arr) - 1)
    
    print("Sorted Array  :", arr)

    # Testing with another array
    arr2 = [3, 2, 8, 5, 1, 4, 23]
    print("\nOriginal Array:", arr2)
    
    merge_sort(arr2, 0, len(arr2) - 1)
    
    print("Sorted Array  :", arr2)
