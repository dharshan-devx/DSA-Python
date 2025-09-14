# recursive_bubble_sort.py
# -------------------------------------------------------
# Topic: Recursive Bubble Sort Algorithm
# Description: Sort an array by recursively moving the maximum
# element to the end in each recursion call.
# Time Complexity: 
#    Worst/Average: O(N^2)
#    Best (optimized): O(N)
# Space Complexity: O(N) due to recursion stack
# Stable Sort: Yes
# -------------------------------------------------------

def recursive_bubble_sort(arr, n):
    """
    Recursively performs Bubble Sort on the array.
    
    Parameters:
    arr (list): The array to sort
    n (int): The size of the current range to sort
    """
    # Base case: If array size is 1, it's already sorted
    if n == 1:
        return

    # One pass of bubble sort: move the largest element to the end
    for i in range(n - 1):
        if arr[i] > arr[i + 1]:
            # Swap adjacent elements if they are in wrong order
            arr[i], arr[i + 1] = arr[i + 1], arr[i]

    # Recursive call for the remaining array (excluding the last element)
    recursive_bubble_sort(arr, n - 1)

# -------------------------------------------------------
# Optimized Recursive Bubble Sort (Early exit if already sorted)
# -------------------------------------------------------
def optimized_recursive_bubble_sort(arr, n):
    """
    Optimized recursive bubble sort with a flag to reduce time 
    complexity in best case (when array is already sorted).
    
    Parameters:
    arr (list): The array to sort
    n (int): The size of the current range to sort
    """
    # Base case
    if n == 1:
        return

    swapped = False

    # Perform one pass
    for i in range(n - 1):
        if arr[i] > arr[i + 1]:
            arr[i], arr[i + 1] = arr[i + 1], arr[i]
            swapped = True

    # If no elements were swapped, array is already sorted
    if not swapped:
        return

    # Recursive call for remaining unsorted elements
    optimized_recursive_bubble_sort(arr, n - 1)

# -------------------------------------------------------
# Example usage and testing
# -------------------------------------------------------
if __name__ == "__main__":
    arr1 = [13, 46, 24, 52, 20, 9]
    print("Original Array:", arr1)
    
    recursive_bubble_sort(arr1, len(arr1))
    print("Sorted Array (Recursive Bubble Sort):", arr1)

    arr2 = [5, 4, 3, 2, 1]
    print("\nOriginal Array:", arr2)
    
    optimized_recursive_bubble_sort(arr2, len(arr2))
    print("Sorted Array (Optimized Recursive Bubble Sort):", arr2)
