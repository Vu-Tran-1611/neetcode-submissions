class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        w1 = word1 
        w2 = word2 
        m = len(w1)
        n = len(w2)

        # dp[i][j] = minimum number of operation to make w1[i:] = w2[j:] 
        dp = [ [float("inf")] * (n+1) for _ in range(m+1) ] 
        
        dp[m][n] = 0 
        for j in range(n): 
            dp[-1][j] = n-j 
        
        for i in range(m): 
            dp[i][-1] = m-i  

        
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
        # 0 m    
        # 1 o
        # 2 n
        # 3 k
        # 4 e
        # 5 y
        # 6 s
        # 7 _           0 0 