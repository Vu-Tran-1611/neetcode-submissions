class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        #dp[i] = minimum number of coins used to make up the anount i 

        dp = [float("inf")]  * (amount+1)

        dp[0] = 0 

        for c in coins: 
            for a in range(1,amount+1): 
                if a-c >= 0: 
                   dp[a] = min(dp[a],dp[a-c] + 1)

        return dp[amount] if dp[amount] != float("inf") else -1