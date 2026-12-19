class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        # dp[ (idx,a) ]: number of way to adds up to amount a 

        dp = {} 

        def dfs(idx,total): 
            if (idx,total) in dp: 
                return dp[(idx,total)] 
            if total > amount or idx >= len(coins): return 0  
            if total == amount: 
                return 1 
            
            dp[(idx,total)] = dfs(idx,total + coins[idx]) + dfs(idx+1,total) 
            return dp[(idx,total)]
        
        return dfs(0,0) 
        