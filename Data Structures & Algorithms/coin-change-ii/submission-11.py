class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        # dp[(idx,a)]: Number of ways to make up amount a using coins[idx] onward 
        dp = {} 

        def dfs(idx,a):  
            if a == 0: 
                return 1 
            if idx < 0 or a < 0: 
                return 0 
            if (idx,a) in dp: 
                return dp[(idx,a)] 

            dp[(idx,a)] = dfs(idx,a - coins[idx]) + dfs(idx-1,a) 
            return dp[(idx,a)] 
        
        return dfs(len(coins)-1,amount) 