class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        dp = {}

        def dfs(idx,canBuy): 

            if (idx,canBuy) in dp: 
                return dp[(idx,canBuy)]
            if idx >= len(prices): 
                return 0
            
            cool = dfs(idx+1,canBuy) 

            # can buy stock 
            if canBuy: 
                buy = dfs(idx+1,not canBuy) - prices[idx]   
                dp[(idx,canBuy)] = max(buy,cool)
            # can sell stock 
            else: 
                sell = dfs(idx+2,not canBuy) + prices[idx]
                dp[(idx,canBuy)] = max(sell,cool) 
            
            return dp[(idx,canBuy)] 
        
        return dfs(0,True)
 