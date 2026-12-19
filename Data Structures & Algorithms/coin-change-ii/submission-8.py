class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        dp = defaultdict(int)

        def dfs(idx,total):   
            if (idx,total) in dp: 
                return dp[(idx,total)]
            if total == amount: 
                return 1    
            if idx >= len(coins) or total > amount: 
                return 0 
            
            dp[(idx,total)] += dfs(idx,total + coins[idx]) 
            dp[(idx,total)] += dfs(idx+1,total) 

            return dp[(idx,total)] 
        
        return dfs(0,0) 

 
            