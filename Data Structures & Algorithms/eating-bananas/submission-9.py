class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l = 1 
        r = max(piles)  
        bestRate = r 
        while l <= r: 
            rate = (l+r) // 2 # banana/hour  
            neededHour = 0 
            for p in piles: 
                neededHour += math.ceil(p/rate)  
            
            if neededHour <= h: 
                bestRate = min(bestRate,rate)  
                r = rate - 1  

            else: 
                l = rate + 1
        
        return bestRate
