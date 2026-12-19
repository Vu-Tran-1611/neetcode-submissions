class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        m = len(s) 
        n = len(t) 
        
        if m < n: return 0 

        # dp[i][j] = Number of distinct subsequences of s[i:] equal t[j:] 
        dp = [[0] * (n+1) for _ in range(m+1)] 

        for i in range(m+1): 
            dp[i][-1] = 1 
        
        for i in range(m-1,-1,-1): 
            for j in range(n-1,-1,-1):
                if s[i] == t[j]: 
                    dp[i][j] += dp[i+1][j+1] + dp[i+1][j] 
                else: 
                    dp[i][j] += dp[i+1][j] 
                
        #       0 1 2 3  
        #       c a t _ 
        # 0 c         1
        # 1 a         1
        # 2 a         1 
        # 3 a         1
        # 4 t     . x 1 
        # 5 _   0 0 0 1


        return dp[0][0]