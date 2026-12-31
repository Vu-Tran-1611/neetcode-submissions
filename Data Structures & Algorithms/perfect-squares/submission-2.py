import math
class Solution:
    def numSquares(self, n: int) -> int:
        # dp[i] = least number of perfect square numbers that sum to n 
        dp = {} 

        def dfs(i):  
            if i == 0: return 0 
            if i in dp: return dp[i]

            for k in range(math.isqrt(i) + 1):  
                dp[i] = min(dfs(i), 1 + dfs(i - k * k))  
            
            return dp[i] 
        
        return dfs(n)