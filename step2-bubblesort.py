def bubble_sort(arr):
    """
    Sorts the input list using the Bubble Sort algorithm.

    :param arr: List of integers
    :return: Sorted list in ascending order


  
Bubble Sort Algorithm

Bubble Sort is a simple comparison-based sorting algorithm.

At each step, it repeatedly compares adjacent elements and swaps them
if they are in the wrong order. This process is repeated until the
array is fully sorted.

Time Complexity:
    - Best Case: O(n) [when the array is already sorted]
    - Average Case: O(n^2)
    - Worst Case: O(n^2)
Space Complexity:
    - O(1) (in-place sort)

Author: Dharani Manchala

"""

    
    n = len(arr)
    for i in range(n):
        # Optimization: Track if any swap happened in this pass
        swapped = False
        for j in range(0, n - i - 1):
            # Swap if the element found is greater than the next
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        # If no swap happened, list is already sorted
        if not swapped:
            break
    return arr


# ✅ Example usage:
if __name__ == "__main__":
    sample_array = [64, 34, 25, 12, 22, 11, 90]
    print("Original array:", sample_array)
    sorted_array = bubble_sort(sample_array.copy())
    print("Sorted array:  ", sorted_array)
# timecomplexity: