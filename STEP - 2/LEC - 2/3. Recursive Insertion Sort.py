# recursive_insertion_sort.py
# -------------------------------------------------------
# Topic: Recursive Insertion Sort Algorithm
# Description: Sort an array by recursively inserting each
# element from the unsorted part into the correct position 
# of the sorted part.
# Time Complexity:
#    Worst/Average: O(N^2)
#    Best (already sorted): O(N)
# Space Complexity: O(N) due to recursion stack
# Stable Sort: Yes
# -------------------------------------------------------

def recursive_insertion_sort(arr, i, n):
    """
    Recursively performs Insertion Sort on the array.
    
    Parameters:
    arr (list): The array to sort
    i (int): The index of the current element to insert
    n (int): Total size of the array
    """
    # Base case: if index reaches n, the array is sorted
    if i == n:
        return

    # Store the current element to be positioned
    key = arr[i]
    j = i - 1

    # Move elements of arr[0..i-1], that are greater than key,
    # one position ahead to make space for key
    while j >= 0 and arr[j] > key:
        arr[j + 1] = arr[j]  # Shift element right
        j -= 1

    # Place the key element in its correct position
    arr[j + 1] = key

    # Recursive call for next element
    recursive_insertion_sort(arr, i + 1, n)

# -------------------------------------------------------
# Example usage and testing
# -------------------------------------------------------
if __name__ == "__main__":
    arr1 = [13, 46, 24, 52, 20, 9]
    print("Original Array:", arr1)

    recursive_insertion_sort(arr1, 0, len(arr1))
    print("Sorted Array (Recursive Insertion Sort):", arr1)

    arr2 = [5, 4, 3, 2, 1]
    print("\nOriginal Array:", arr2)

    recursive_insertion_sort(arr2, 0, len(arr2))
    print("Sorted Array (Recursive Insertion Sort):", arr2)
