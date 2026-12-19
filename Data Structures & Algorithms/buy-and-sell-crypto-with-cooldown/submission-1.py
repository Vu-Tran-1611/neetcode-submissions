class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        mp = {} 

        def dfs(day,canBuy): 
            if day >= len(prices): 
                return 0 
            
            if (day,canBuy) in mp: return mp[(day,canBuy)]  
            cool = dfs(day+1,canBuy)
            if canBuy: 
                buy = dfs(day+1,not canBuy) - prices[day] 
                mp[(day,canBuy)] = max(buy,cool)
            
            else: 
                sell = dfs(day+2,not canBuy) + prices[day] 
                mp[(day,canBuy)] = max(sell,cool) 
            
            return mp[(day,canBuy)] 

        return dfs(0,True)
