# 7. Fibonacci Sequence (Recursive)
# Problem: Generate nth Fibonacci number using recursion
# Example: fibonacci(5) -> 5 (sequence: 0,1,1,2,3,5) starts with 0 and 1 then you keep adding the previous element and get the next element
# 0 + 1 -> 1
# 1 + 1 -> 2
# 1 + 2 -> 3 .....
# Time: O(2^n), Space: O(n) due to recursion stack
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

# Optimized version with memoization(this means you dont re compute previously computed values hence saving TC)
# Time: O(n), Space: O(n)
# NOTE we are creating a default empty dict to be used, you could also just put it inside a function no issues
def fibonacci_memo(n, memo={}):
    if n in memo:
        return memo[n]
    if n <= 1:
        return n
    memo[n] = fibonacci_memo(n - 1, memo) + fibonacci_memo(n - 2, memo)
    return memo[n]
