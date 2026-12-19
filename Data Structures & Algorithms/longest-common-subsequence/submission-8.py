class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        m = len(text1) 
        n = len(text2) 
        dp = [ [0] * (n+1) for _ in range(m+1) ] 

        for r in range(m-1,-1,-1): 
            for c in range(n-1,-1,-1): 
                if text1[r] == text2[c]: 
                    dp[r][c] = 1 + dp[r+1][c+1] 
                else: 
                    dp[r][c] = max(dp[r+1][c],dp[r][c+1]) 
        
        return dp[0][0] 
        #       0 1 2 3 
        #       c a t _
        #  0 c        0
        #  1 r        0
        #  2 a        0
        #  3 b      * 0
        #  4 t  1 1 1 0
        #  5 _  0 0 0 0