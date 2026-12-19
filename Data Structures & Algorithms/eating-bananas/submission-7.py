import math 
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        rate = max(piles) 
        l = 1 
        r = rate 

        while l <= r: 
            m = (l+r) // 2 
            hours = 0  
            for p in piles: 
                hours += math.ceil(p/m)  

            if hours <= h: 
                rate = min(m,rate) 
                r = m - 1 
            else: 
                l = m + 1 
        return rate 
