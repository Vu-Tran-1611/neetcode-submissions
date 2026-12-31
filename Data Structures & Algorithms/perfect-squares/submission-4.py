import math 
class Solution:
    def numSquares(self, n: int) -> int:
        # dp[i] = Least number of perfect square numbers that sum to n 
        dp = [float("inf")] * (n+1) 
        dp[0] = 0 

        for i in range(1,n+1): 
            for k in range(math.isqrt(n) + 1): 
                dp[i] = min(dp[i], 1 + dp[i - k ** 2]) 

        return dp[n] 

        