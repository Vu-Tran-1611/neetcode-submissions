class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # dp[(idx,a)]: 
        # Min Number of coins to make up amount 
        # a starting from coins[idx] onward  
        dp = {} 

        def dfs(idx,a):  
            if idx >= len(coins): 
                if a > 0:  
                    return float("inf")  
                return 0 
            if a <= 0: 
                return 0 
            if (idx,a) in dp: 
                return dp[(idx,a)]
            
            if a - coins[idx] >= 0 : 
                dp[(idx,a)] = min(
                    dfs(idx+1,a),
                    dfs(idx,a - coins[idx]) + 1 
                ) 
            else: 
                dp[(idx,a)] = dfs(idx+1,a) 

            return dp[(idx,a)] 
            
        output = dfs(0,amount) 

        return output if output != float("inf") else -1  