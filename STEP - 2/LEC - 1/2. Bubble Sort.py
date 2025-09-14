# Bubble Sort Algorithm in Python
# -------------------------------
# Idea: Repeatedly compare adjacent elements and swap them if they are in the wrong order.
# After each pass, the largest element "bubbles up" to its correct position at the end.

def bubble_sort(arr):
    n = len(arr)  # Get length of array
    
    # Outer loop → controls number of passes
    for i in range(n - 1):  # We need n-1 passes
        swapped = False  # Optimization flag (to check if array already sorted)
        
        # Inner loop → Compare adjacent elements
        for j in range(n - i - 1):  
            if arr[j] > arr[j + 1]:
                # Swap if elements are in wrong order
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        
        # Debug print (shows array after each pass)
        print(f"Pass {i+1}: {arr}")
        
        # If no swaps → array already sorted
        if not swapped:
            break

    return arr


# -----------------------
# Example Usage
arr1 = [13, 46, 24, 52, 20, 9]
arr2 = [5, 4, 3, 2, 1]

print("Original:", arr1)
print("Sorted:", bubble_sort(arr1[:]))  # [:] to avoid modifying original

print("\nOriginal:", arr2)
print("Sorted:", bubble_sort(arr2[:]))
