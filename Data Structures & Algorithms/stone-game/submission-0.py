class Solution:
    def stoneGame(self, piles: List[int]) -> bool:  
        n = len(piles)
        totalStone = sum(piles)
        # dp[(i,j)] = maximum of stone that Alice can take 
        #             from piles in range [i,j] 
        dp = {}
        
        def dfs(i,j): 
            
            if abs(j - i) < n//2: return 0 
            if (i,j) in dp: return dp[(i,j)]

            dp[(i,j)] = max(
                piles[i] + dfs(i+1,j), 
                piles[j] + dfs(i,j-1) 
            )           

            return dp[(i,j)]


        maxAlice = dfs(0,n-1)
        maxBob = totalStone - maxAlice 

        return maxAlice > maxBob