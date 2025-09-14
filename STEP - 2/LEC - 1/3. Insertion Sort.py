# Insertion Sort Algorithm in Python
# ----------------------------------
# Idea: Build the sorted array one element at a time.
# For each new element, shift larger elements to the right and insert it at the correct position.

def insertion_sort(arr):
    n = len(arr)
    
    # Outer loop picks elements one by one (starting from 1, since arr[0] is already sorted)
    for i in range(1, n):
        key = arr[i]   # Current element to be placed in correct position
        j = i - 1
        
        # Inner loop: shift elements greater than 'key' one step right
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        
        # Place 'key' at its correct position
        arr[j + 1] = key
        
        # Debug print to show progress
        print(f"Pass {i}: {arr}")
    
    return arr


# -----------------------
# Example Usage
arr1 = [13, 46, 24, 52, 20, 9]
arr2 = [5, 4, 3, 2, 1]

print("Original:", arr1)
print("Sorted:", insertion_sort(arr1[:]))

print("\nOriginal:", arr2)
print("Sorted:", insertion_sort(arr2[:]))
