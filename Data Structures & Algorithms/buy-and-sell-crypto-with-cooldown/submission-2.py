class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = {}
        def dfs(day,canBuy): 

            if day >= len(prices): 
                return 0 
            if (day,canBuy) in profit: 
                return profit[(day,canBuy)]
            cool = dfs(day+1,canBuy)
            if canBuy: 
                buy = dfs(day+1,not canBuy) - prices[day]
                profit[(day,canBuy)] = max(buy,cool) 
            else: 
                sell = dfs(day+2,not canBuy) + prices[day]
                profit[(day,canBuy)] = max(sell,cool)
            
            return profit[(day,canBuy)]
        
        return dfs(0,True) 
