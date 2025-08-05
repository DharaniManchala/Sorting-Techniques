"""🔢 Insertion Sort – Full Guide
✅ What is Insertion Sort?
Insertion Sort is a simple sorting algorithm that builds the final sorted array one item at a time by repeatedly inserting the next element into the correct position of the already sorted part.

📘 How It Works:
Start from index 1 (assuming the 0th element is sorted).

Compare the current element with the previous elements.

Shift all larger elements one position to the right.

Insert the current element in the correct position."""
def insertionsort(arr):
    for i in range(1,len(arr)):
        key=arr[i]
        j=i-1
        if arr[j]>key:
            arr[j+1]=arr[j]
            j-=1
        arr[j+1]=key
    return arr
# Time Complexity:
# Best Case: O(n) [when the array is already sorted]
# Average Case: O(n^2)
# Worst Case: O(n^2)
# Space Complexity: O(1) (in-place sort)