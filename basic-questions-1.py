# 1. Prime Number Check
# Problem: Check if a given number is prime (divisible only by 1 and itself)
# Example: is_prime(7) -> True, is_prime(8) -> False
# Time: O(√n), Space: O(1)
def is_prime(n):
    if n < 2:
        return False
    # ** is just taking power, we only go till the root value of N as that's enough
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

# Print All Primes Till N
# Problem: Find and print all prime numbers from 2 to n
# Example: primes_till_n(10) -> [2, 3, 5, 7]
# Time: O(n√n), Space: O(k) where k is number of primes
def primes_till_n(n):
    primes = []
    for num in range(2, n + 1):
        if is_prime(num):
            primes.append(num)
    return primes
