class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # dp[a] = minimum coins needed to make up amount a 
         
        dp = [float("inf")] * len(amount+1) 

        dp[0] = 0 

        for i in range(len(coins)):  
            for a in range(1,amount+1): 
                if a - coins[i] >= 0: 
                    dp[a] = min( dp[a-coins[i]] + 1, dp[a]) 
        
        return dp[amount] if dp[amount] != float("inf") else -1 

