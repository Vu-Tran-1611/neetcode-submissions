class Solution:
    def stoneGame(self, piles: List[int]) -> bool:  
        n = len(piles)
        totalStone = sum(piles)
        # dp[(i,j)] = Maximum total stones that whoever's turn can achieve 
        #             in range [i,j]
        dp = {}
        
        def dfs(i,j): 
            
            if i > j: return 0
            if (i,j) in dp: return dp[(i,j)]

            dp[(i,j)] = max(
                piles[i] - dfs(i+1,j), 
                piles[j] - dfs(i,j-1) 
            )           

            return dp[(i,j)]


        maxAlice = dfs(0,n-1)

        return maxAlice > 0