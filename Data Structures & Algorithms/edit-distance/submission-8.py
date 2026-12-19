class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        m = len(word1) 
        n = len(word2) 
        w1 = word1 
        w2 = word2 
        
        # dp[i][j] = minimum of operations to make w1[i:] equal w2[j:] 
        dp = [ [float('inf')] * (n+1) for _ in range(m+1)] 
        

        for i in range(n+1): 
            dp[-1][i] = n - i 
        
        for i in range(m+1): 
            dp[i][-1] = m - i 
        
        for i in range(m-1,-1,-1): 
            for j in range(n-1,-1,-1): 
                if w1[i] == w2[j]: 
                    dp[i][j] = dp[i+1][j+1] 
                else: 
                    dp[i][j] = 1 + min(
                        dp[i+1][j], 
                        dp[i][j+1], 
                        dp[i+1][j+1] 
                    )

        return dp[0][0] 

        #       0 1 2 3 4 5 
        #       m o n e y _ 
        # 0  m            7  
        # 1  o            6  
        # 2  n            5 
        # 3  k            4 
        # 4  e            3 
        # 5  y            2 
        # 6  s            1  
        # 7  _  5 4 3 2 1 0 