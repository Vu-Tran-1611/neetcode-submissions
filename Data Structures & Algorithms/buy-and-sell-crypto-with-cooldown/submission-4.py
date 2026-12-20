class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        def dfs(idx,canBuy): 
            if idx >= len(prices): return 0 

            cool = dfs(idx+1,canBuy) 
            if canBuy: 
                profit = dfs(idx+1,not canBuy) - prices[idx]  
                return max(cool,profit)
            else: 
                profit = dfs(idx+2,not canBuy) + prices[idx] 
                return max(cool,profit) 
        
        return dfs(0,True)