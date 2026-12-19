class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        # dp[i]: number of ways to make up amount i 
        dp = [0] * (amount+1) 
        dp[0] = 1 

        for c in coins: 
            for a in range(1,amount+1): 
                if a - c >= 0: 
                    dp[a] += dp[a-c] 
         
        return dp[amount] 



        #       0 1 2 3 4 
        # 1     1 1 1 1 1 
        # 2.    1 0 2 2 3 
        # 3     1 0 0 3 4 

        