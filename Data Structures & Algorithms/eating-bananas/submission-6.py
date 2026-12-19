import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        L = 1 
        R = max(piles) 
        res = R
        while L <= R: 
            m = (L+R) // 2 # rate 
            hr = 0 

            for p in piles: 
                hr += math.ceil(p/m) 
            
            if hr <= h: 
                res = min(res,m) 
                R = m - 1 
            else: 
                L = m + 1 
        
        return res 