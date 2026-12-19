class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # dp[idx,state]: max Profit at day idx which state 
        dp = {}
        def dfs(idx,canBuy): 
            if (idx,canBuy) in dp: 
                return dp[(idx,canBuy)] 
            
            if idx >= len(prices): 
                return 0 

            cool = dfs(idx+1,canBuy) 
            if canBuy: 
                buy = dfs(idx+1,not canBuy) - prices[idx]
                dp[(idx,canBuy)] = max(cool,buy) 
            else: 
                sell = dfs(idx+2,not canBuy) + prices[idx] 
                dp[(idx,canBuy)] = max(cool,sell) 
            
            return dp[(idx,canBuy)] 
        
        return dfs(0,True) 

