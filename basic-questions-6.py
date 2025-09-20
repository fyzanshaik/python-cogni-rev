# 6. Count Occurrences in List
# Problem: Create dictionary showing count of each string in list
# Example: count_strings(["a", "b", "a", "c"]) -> {"a": 2, "b": 1, "c": 1}
# Time: O(n), Space: O(n)
# Input is a dict and output is a list!
def count_strings(lst):
    count = {}
    for item in lst:
        if item in count:
            count[item] += 1
        else:
            count[item] = 1
    return count

# More concise version
def count_strings_quick(lst):
    count = {}
    for item in lst:
        count[item] = count.get(item, 0) + 1
    return count
