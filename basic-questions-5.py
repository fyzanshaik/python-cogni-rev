# 5. Get Unique Values from List
# Problem: Return only unique values (no duplicates) from a list
# Example: get_unique(["a", "b", "a", "c"]) -> ["b", "c"]
# Time: O(n), Space: O(n)
def get_unique(lst):
    count = {}
    # Count occurrences
    # As all lists are iterables this is a easy syntax which says for every item in this list where item is a single element
    # You can change this to using a for i in range(len(lst)) too no issues just would need to change it as count[lst[i]] +=1 ...
    for item in lst:
        if item in count:
            count[item] += 1
        else:
            count[item] = 1

    # Get items with count = 1
    result = []
    for item, cnt in count.items():
        if cnt == 1:
            result.append(item)
    return result

# Using list comprehension
def get_unique_quick(lst):
    count = {}
    for item in lst:
        count[item] = count.get(item, 0) + 1
    return [item for item, cnt in count.items() if cnt == 1]
