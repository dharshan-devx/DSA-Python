# Problem: Find the Nth Fibonacci number.
# Fibonacci sequence:
# F(0) = 0, F(1) = 1
# For N >= 2 → F(N) = F(N-1) + F(N-2)

# ---------------------------------------------------------
# APPROACH 1: Recursive (Naive)
# ---------------------------------------------------------

def fib_recursive(n: int) -> int:
    """
    Recursive approach to calculate Fibonacci number.
    Time Complexity: O(2^n) -> very slow for large n
    Space Complexity: O(n)  -> due to recursion stack
    """
    if n == 0:
        return 0
    if n == 1:
        return 1
    
    return fib_recursive(n - 1) + fib_recursive(n - 2)


# ---------------------------------------------------------
# APPROACH 2: Memoization (Top-Down DP)
# ---------------------------------------------------------

def fib_memo(n: int, dp: dict = None) -> int:
    """
    Recursive + Memoization approach.
    Stores already computed Fibonacci numbers in a dictionary (dp).
    Time Complexity: O(n)
    Space Complexity: O(n) due to recursion + dp storage
    """
    if dp is None:
        dp = {}
    
    if n == 0:
        return 0
    if n == 1:
        return 1
    
    if n in dp:
        return dp[n]
    
    dp[n] = fib_memo(n - 1, dp) + fib_memo(n - 2, dp)
    return dp[n]


# ---------------------------------------------------------
# APPROACH 3: Iterative (Bottom-Up DP / Tabulation)
# ---------------------------------------------------------

def fib_iter(n: int) -> int:
    """
    Iterative dynamic programming (tabulation).
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    if n == 0:
        return 0
    if n == 1:
        return 1
    
    dp = [0] * (n + 1)
    dp[0], dp[1] = 0, 1
    
    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]
    
    return dp[n]


# ---------------------------------------------------------
# APPROACH 4: Optimized Iterative (Space Optimized DP)
# ---------------------------------------------------------

def fib_optimized(n: int) -> int:
    """
    Iterative approach using only two variables.
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    if n == 0:
        return 0
    if n == 1:
        return 1
    
    prev2 = 0
    prev1 = 1
    
    for _ in range(2, n + 1):
        curr = prev1 + prev2
        prev2 = prev1
        prev1 = curr
    
    return prev1


# ---------------------------------------------------------
# TEST CASES
# ---------------------------------------------------------

if __name__ == "__main__":
    n = 10  # Example input
    
    print(f"Fibonacci number at position {n} using recursion: {fib_recursive(n)}")
    print(f"Fibonacci number at position {n} using memoization: {fib_memo(n)}")
    print(f"Fibonacci number at position {n} using iterative DP: {fib_iter(n)}")
    print(f"Fibonacci number at position {n} using optimized DP: {fib_optimized(n)}")
