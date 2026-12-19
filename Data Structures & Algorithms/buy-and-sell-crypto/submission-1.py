class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        profit = 0 
        min_buy = prices[0] 


        for i in range(1,len(prices)): 
            profit = max(prices[i] - min_buy, profit) 
            min_buy = min(min_buy,prices[i]) 

        if profit < 0: return 0

        return profit 


