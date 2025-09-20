# 8. Divide Array into Sub-arrays
# Problem: Divide array of size n into sub-arrays of size m
# Example: divide_array([1,2,3,4,5,6], 2) -> [[1,2], [3,4], [5,6]]
# Time: O(n), Space: O(n)
# A subarray is just a contiguous part of an array eg: [1,2,3] all subarrs: [](empty arr is always subarr),[1],[1,2],[1,2,3],[2],[2,3],[3]
# Math formulae to know the count of all subarrs is n*(n+1)/2 where n is size of an arr
def divide_array(arr, m):
    result = []
    for i in range(0, len(arr), m):
        result.append(arr[i:i + m])
    return result

# Recursive version
# Time: O(n), Space: O(n) due to recursion stack
def divide_array_recursive(arr, m):
    if len(arr) <= m:
        return [arr] if arr else []
    return [arr[:m]] + divide_array_recursive(arr[m:], m)
