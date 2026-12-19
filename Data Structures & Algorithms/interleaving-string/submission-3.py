class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        m = len(s1) 
        n = len(s2) 
        p = len(s3) 
        if m + n != p: return False 
        # dp[i][j] = True if interleave between s1[i:] and s2[j:] 
        #            equal to s3[k:] for k from 0 to p-1 

        dp = [[False] * (n+1) for _ in range(m+1)] 
        dp[m][n] = True 
   

        #   b b b b _ 
        # a F F F F F
        # a F F F F F
        # a F F F F F
        # a F F F F T
        # _ F F F F T 

        # a a b b b b a a  
        #             k 
        for i in range(m,-1,-1):  
            for j in range(n,-1,-1):    
                res = False 
                if i < m and s1[i] == s3[i + j]: 
                    res = dp[i+1][j]  
                if not res and j < n and s2[j] == s3[i + j]: 
                    res = dp[i][j+1]   
                dp[i][j] = res if res == True else dp[i][j]
      
        return dp[0][0] 



