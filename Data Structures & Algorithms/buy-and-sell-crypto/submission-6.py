class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        minBuy = float("inf") 

        for p in prices: 
            minBuy = min(p,minBuy) 
            profit = max(profit,p - minBuy) 
        
        return profit 

        # 10 1 5 6 7 1 
        #          i 
        # p = 5    
        # m = 1    
         
