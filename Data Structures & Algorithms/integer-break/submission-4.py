class Solution:
    def integerBreak(self, n: int) -> int:
        # dp[i] = maximum product of k postive integer that i divided by k 

        dp = {} 

        def dfs(i):  
            if i == 1: 
                return 1
            if i in dp: 
                return dp[i] 
            
            dp[i] = 1
            for j in range(2,i+1): 
                dp[i] = max(dp[i], (i//j)**j, j * dfs(i//j) )

            return dp[i] 
        
        return dfs(n)  


        # 12: 6 + 6 => 6^2 = 36 
        # 12: 4 + 4 + 4 => 4^3 = 64  
        # 12: 3 + 3 + 3 + 3 => 3^4 =81 
        # 12: 2 + 2 + 2 + 2 + 2 + 2 => 2^6 = 64 
        # 12: 1 + 1 + 1 + ... + 1 => 1 ^ 12 = 1
