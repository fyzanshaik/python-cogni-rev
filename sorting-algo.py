#In interview always start with explaining about bubble sort explain its ttradeoffs and then quikcly implementing merge sort

#Bubble basically "bubbelss" up the smallest value to its position at every iteration hence bubble sort name
# Bubble Sort - Time: O(n²), Space: O(1)
# Tradeoffs: Simple, stable, in-place but slow for large data
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr

# Selection Sort - Time: O(n²), Space: O(1)
# Tradeoffs: Minimizes swaps, in-place but not stable
def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr

# Merge Sort - Time: O(n log n), Space: O(n)
# Tradeoffs: Consistent performance, stable but uses extra space
# In interview always go for merge sort, why? Its always o(nlogn) but it uses extra memeory , whereas something like quicksort can be detremental if elements are sorted
# MERGE SORT USES DIVIDE AND SORT TECHNIQUE meaning each array is divided half and then that half in half and it continues until only one element and then it combines them
#MERGE sort uses two functions one to divide and and one to sort+add it up or merge lol that is the right word
def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    while i < len(left):
        result.append(left[i])
        i += 1

    while j < len(right):
        result.append(right[j])
        j += 1

    #You could avoid writing those two while loops above and be a smartass by using extend keyword
    # result.extend(left[i:])
    # result.extend(right[j:]) does the same thing
    return result

# Test with same array
arr = [64, 34, 25, 12, 22, 11, 90]
# I am passing as .copy well something to understand is lists are passed by reference! meaning their orignal value can be changed and as I do not want that to happen I am
# passing as copy so that other algos can do it too
print("Original:", arr)
print("Bubble Sort:", bubble_sort(arr.copy()))
print("Selection Sort:", selection_sort(arr.copy()))
print("Merge Sort:", merge_sort(arr.copy()))
