# 2. String Reversal
# Problem: Reverse a given string
# Example: reverse_string("hello") -> "olleh"
# Time: O(n), Space: O(n)
def reverse_string(s):
    result = ""
    for i in range(len(s) - 1, -1, -1):
        result += s[i]
    return result

# One-liner using slicing
def reverse_string_quick(s): return s[::-1]

# Recursive version
# Time: O(n), Space: O(n) due to recursion stack
def reverse_string_recursive(s):
    if len(s) <= 1:
        return s
    return s[-1] + reverse_string_recursive(s[:-1])
