class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # dp[i] = Min coins used to made up amount i 
        dp = [float("inf")] * (amount+1)  
        dp[0] = 0

        for a in range(1,amount+1): 
            for c in coins: 
                if a-c >= 0: 
                    dp[a] =  1 + min(dp[a],dp[a-c]) 

        return dp[amount] if dp[amount] != float("inf") else -1