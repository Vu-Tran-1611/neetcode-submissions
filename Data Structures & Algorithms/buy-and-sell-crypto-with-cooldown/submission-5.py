class Solution:
    def maxProfit(self, prices: List[int]) -> int:  
        dp = {}
        def dfs(idx,canBuy):  
            
            if idx >= len(prices): return 0 
            if (idx,canBuy) in dp: 
                return dp[(idx,canBuy)] 

            cool = dfs(idx+1,canBuy) 
            if canBuy: 
                profit = dfs(idx+1,not canBuy) - prices[idx]   
                dp[(idx,canBuy)] = profit 
                return max(cool,profit)
            else: 
                profit = dfs(idx+2,not canBuy) + prices[idx]  
                dp[(idx,canBuy)] = profit
                return max(cool,profit) 
        
        return dfs(0,True)