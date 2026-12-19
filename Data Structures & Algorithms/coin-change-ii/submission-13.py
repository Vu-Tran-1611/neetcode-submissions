class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        # dp[(idx,a)] = Number of distinct combinations that total up to amount a 
        #               Using coins starting from idx to 0 

        dp = {} 

        def dfs(idx,a): 

            if a == 0: return 1 
            if idx < 0: 
                if a > 0: return 0 
                return 1 
            if (idx,a) in dp: 
                return dp[(idx,a)] 

            if a - coins[idx] >= 0: 
                dp[(idx,a)] = dfs(idx-1,a) + dfs(idx,a-coins[idx]) 
            else: 
                dp[(idx,a)] = dfs(idx-1,a)

            return dp[(idx,a)] 
        
        return dfs(len(coins)-1,amount) 
