class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        mp = {}

        def dfs(i, canBuy):
            if i >= len(prices):
                return 0 
            if (i,canBuy) in mp: return mp[(i,canBuy)]

            cool = dfs(i+1, canBuy) 
            if canBuy: 
                buy = dfs(i+1, not canBuy) - prices[i]
                mp[(i,canBuy)] = max(buy,cool)
            else: 
                sell = dfs(i+2, not canBuy) + prices[i]
                mp[(i,canBuy)] = max(sell,cool)
            return mp[(i,canBuy)]

        return dfs(0, True)
