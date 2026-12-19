class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0 
        minBuy = prices[0] 

        for i in range(1,len(prices)): 
            profit = max(profit, prices[i] - minBuy ) 
            minBuy = min(minBuy, prices[i] ) 
        
        return profit 
    

    
