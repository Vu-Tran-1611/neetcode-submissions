class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        m,n = len(text1),len(text2) 
        # dp[i][j] = max LCS between text1[i: ] and text2[j: ]
        dp = [[0] * (n+1) for _ in range(m+1)] 
        for i in range(m-1,-1,-1): 
            for j in range(n-1,-1,-1): 
                if text1[i] == text2[j]: 
                    dp[i][j] = 1 + dp[i+1][j+1]
                
                else: 
                    dp[i][j] = max(dp[i+1][j],dp[i][j+1]) 
        
        # i,j = 0,0  
        # out = []
        # while i < m and j < n: 
        #     if text1[i] == text2[j]:  
        #         out.append(text1[i])
        #         i += 1 
        #         j += 1 
        #     else: 
        #         if dp[i+1][j] > dp[i][j+1]: 
        #             i += 1 
        #         else:
        #             j += 1 
        
  

        return dp[0][0]
