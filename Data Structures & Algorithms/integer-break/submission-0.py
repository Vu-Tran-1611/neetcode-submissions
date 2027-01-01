class Solution:
    def integerBreak(self, n: int) -> int:
        # dp[i] = maximum product of k postive integer that i divided by k 

        dp = {} 

        def dfs(i):  
            if i == 1: 
                return i 
            if i in dp: 
                return dp[i] 
            
            dp[i] = i
            for j in range(2,i+1): 
                if i % j == 0: 
                    dp[i] = max( dp[i], dfs(i//j) ** j )

            return dp[i] 
        
        return dfs(n)  


        # 12: 6 + 6 => 6^2 = 36 
        # 12: 4 + 4 + 4 => 4^3 = 64  
        # 12: 3 + 3 + 3 + 3 => 3^4 =81 
        # 12: 2 + 2 + 2 + 2 + 2 + 2 => 2^6 = 64 
        # 12: 12 => 12 ^ 1 = 12 
