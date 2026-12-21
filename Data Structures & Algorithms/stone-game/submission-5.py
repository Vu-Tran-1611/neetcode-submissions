class Solution:
    def stoneGame(self, piles: List[int]) -> bool:
        n = len(piles)
        # dp[(i,j)] = Maximum total stones that whoever's turn can achieve 
        #             in range [i,j]
        dp = [[0] * n for _ in range(n)] 

        for i in range(n): 
            dp[i][i] = piles[i]
        
        for i in range(n-2,-1,-1): 
            for j in range(i+1,n): 
                dp[i][j] = max(
                    piles[i] - dp[i+1][j], 
                    piles[j] - dp[i][j-1] 
                )

        maxAlice = dp[0][len(piles)-1]  
        return maxAlice > 0 
        
        # n // 2 = 2 
        #       0 1 2 3 
        #       1 2 3 1 
        # 0 1   1  
        # 1 2   0 2 
        # 2 3   0 0 3 
        # 3 1   0 0 0 1 