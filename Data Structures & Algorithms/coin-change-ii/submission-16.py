class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        # dp[a]: Number of distinct combination total up to amount a 
        dp = [0] * (amount+1) 
        dp[0] = 1 

        for c in coins: 
            for a in range(amount+1): 
                if a - c >= 0: 
                    dp[a] += dp[a-c] 
                else: 
                    dp[a] = dp[a]
        return dp[amount] 
        
