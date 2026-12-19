class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # dp[(idx,a)]: Minimum coins needed to make up amount a 
        #              Using coins from idx to 0, assuming 0-indexed array
        #              For both dp and coins array 
        dp = {}
        def dfs(idx,a): 
            if a == 0: 
                return 0 
            if idx < 0: 
                if a > 0: return float('inf') 
                return 0  
            if (idx,a) in dp: 
                return dp[(idx,a)] 
                
            if a - coins[idx] >= 0: 
                dp[(idx,a)] = min(dfs(idx-1,a), dfs(idx,a-coins[idx]) + 1)
            
            else: 
                dp[(idx,a)] = dfs(idx-1,a) 
            
            return dp[(idx,a)]  

        out = dfs(len(coins)-1,amount) 
        return out if out != float("inf") else -1
