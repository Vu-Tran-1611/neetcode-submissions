class Solution:
    def stoneGame(self, piles: List[int]) -> bool:
        n = len(piles)
        # dp[i][j] = maxium stones Alice can take from piles in range (i,j)
        dp = [[0] * n for _ in range(n)] 

        for i in range(n): 
            for j in range(n-1,-1,-1): 
                if i > j: dp[i][j] = 0 
        
        for i in range(n-1): 
            for j in range(n-1,-1,-1): 
                dp[i][j] = max(
                    piles[i] - dp[i+1][j], 
                    piles[j] - dp[i][j-1] 
                )

        maxAlice = dp[0][len(piles)-1]  
        return maxAlice > 0 
        
        # n // 2 = 2 
        #       0 1 2 3 
        #       1 2 3 1 
        # 0 1   A 
        # 1 2   0 
        # 2 3   0 0 
        # 3 1   0 0 0 