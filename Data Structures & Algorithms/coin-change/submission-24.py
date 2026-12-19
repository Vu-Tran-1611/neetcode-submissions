class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # dp[idx][a]: Minimum coins needed to make up amount a 
        #             Using coins from 1 to idx (inclusive),  
        #             Assuming 1-indexed array for dp and coins 

        dp = [ [float("inf")] * (amount+1) for _ in range(len(coins)+1) ]  
        for i in range(len(coins)): 
            dp[i][0] = 0 

        for i in range(1,len(coins)+1): 
            coin = coins[i-1]
            for a in range(amount+1): 
                if a - coin >= 0: 
                    dp[i][a] = min(dp[i][a-coin] + 1,dp[i-1][a])  
                else: dp[i][a] = dp[i-1][a]

        output = dp[len(coins)][amount] 
        return output if output != float("inf") else -1 
        

