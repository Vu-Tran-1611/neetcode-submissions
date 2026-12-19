class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        # dp[idx][a]: Number of distinct combination total up to a 
        #             Using coins from 0 to idx 

        dp = [ [0] * (amount+1) for _ in range(len(coins) + 1)] 
        for i in range(len(coins) + 1): 
            dp[i][0] = 1  

        for i in range(1,len(coins) + 1): 
            coin = coins[i-1] 
            for j in range(amount+1):  
                if j - coin >= 0:  
                    dp[i][j] = dp[i-1][j] + dp[i][j-coin] 
                else: 
                    dp[i][j] = dp[i-1][j] 
        

        return dp[len(coins)][amount] 
