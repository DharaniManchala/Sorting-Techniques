# Filename: selection_sort.py

def selection_sort(arr):
    """
    Sorts the given list in ascending order using the Selection Sort algorithm.

    Parameters:
    arr (List[int]): The list of integers to be sorted.

    Returns:
    None: The list is sorted in-place.
    """
    n = len(arr)
    for i in range(n - 1):
        # Assume the minimum is at the current position
        min_index = i

        # Search for the smallest value in the unsorted portion
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j

        # Swap the found minimum with the first unsorted element
        arr[i], arr[min_index] = arr[min_index], arr[i]


# ------------------------
# Example usage
# ------------------------
if __name__ == "__main__":
    arr = [64, 25, 12, 22, 11]
    print(f"Original array: {arr}")
    selection_sort(arr)
    print(f"Sorted array: {arr}")  # Output: [11, 12, 22, 25, 64]
# time complexity: O(n^2)
# space complexity: O(1)