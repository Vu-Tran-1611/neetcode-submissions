class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        #    amount   4   3   2   1   0 
        #             4   3   2   1   0  
        # 0 1                 2   1   1  
        # 1 2         1   0   1   0   1  
        # 2 3         0   1   0   0   1  
        # coin 

        dp = [0] * (amount+1) 
        dp[0] = 1 
        for c in range(len(coins)-1,-1,-1): 
            copy_dp = dp.copy() 
            for a in range(1,amount+1):  
                if a - coins[c] >=0 : 
                    copy_dp[a] += copy_dp[a-coins[c]] 
            dp = copy_dp 

        return dp[amount]

  