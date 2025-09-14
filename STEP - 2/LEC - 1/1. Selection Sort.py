# Selection Sort Algorithm in Python
# ----------------------------------
# Idea: Divide the array into two parts:
# (1) The sorted part (grows from left to right)
# (2) The unsorted part (shrinks as we move forward)
# At each step, pick the smallest element from the unsorted part
# and swap it with the first element of the unsorted part.

def selection_sort(arr):
    n = len(arr)  # Get the length of the array

    # Outer loop → Fix one position at a time
    for i in range(n - 1):  # Runs n-1 times
        # Assume the first element of the unsorted part is the minimum
        min_index = i

        # Inner loop → Find the index of the minimum element
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j  # Update min_index if a smaller element is found

        # Swap the found minimum element with the first element of unsorted part
        arr[i], arr[min_index] = arr[min_index], arr[i]

        # Print step (to see how the array changes after each iteration)
        print(f"Step {i+1}: {arr}")

    return arr


# --------------------------
# Example Usage:
arr1 = [13, 46, 24, 52, 20, 9]
arr2 = [5, 4, 3, 2, 1]

print("Original:", arr1)
print("Sorted:", selection_sort(arr1[:]))  # [:] to keep original intact

print("\nOriginal:", arr2)
print("Sorted:", selection_sort(arr2[:]))
