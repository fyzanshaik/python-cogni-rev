# 4. Find Letters Appearing Consecutively
# Problem: Find characters that appear two or more times consecutively
# Example: consecutive_chars("hello") -> ['l'], consecutive_chars("aabbcc") -> ['a', 'b', 'c']
# Time: O(n), Space: O(n)
# Input is a string here! and output is a list of char values
def consecutive_chars(s):
    result = []
    for i in range(len(s) - 1):
        if s[i] == s[i + 1] and s[i] not in result:
            result.append(s[i])
    return result
