class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        # dp[i] = number of coins made up to amount i 
        dp = [0] * (amount+1) 
        dp[0] = 1 

        for i in range(len(coins)-1,-1,-1):
            copy_dp = dp.copy() 
            for j in range(amount+1): 
                if j - coins[i] >= 0 : 
                    copy_dp[j] += copy_dp[j - coins[i]] 
            dp = copy_dp
        return dp[amount] 

#       5 4 3 2 1 0 
# 1
# 2               1
# 3     0 0 0 0 0 1  