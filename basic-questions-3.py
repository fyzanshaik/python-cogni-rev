# 3. Find Common Elements in Two Arrays
# Problem: Find elements that exist in both arrays
# Example: common_elements([1,2,3], [2,3,4]) -> [2, 3]
# Time: O(n*m), Space: O(k) where k is number of common elements
def common_elements(arr1, arr2):
    result = []
    for item in arr1:
        # in english this is, for every item in arr1 check if that same item is in arr2 if it is add it to result and make sure its not previously
        # added to a result
        if item in arr2 and item not in result:
            result.append(item)
    return result

# More efficient using sets
# As sets only store the unique elements we can get a union of both their unique elements and convert them into a list at the end
def common_elements_quick(arr1, arr2): return list(set(arr1) & set(arr2))
