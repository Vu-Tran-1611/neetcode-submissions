class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l = 1
        r = max(piles) 
        res = r # res = banana / hour 

        while l <= r: 
            m = (l+r) // 2 #   m = banana / hour 
            hour = 0
            for p in piles: # p = banana
                hour += math.ceil(p/m) 
            
            if hour <= h:
                res = min(res,m) 
                r = m - 1 
            else: 
                l = m + 1  

        return res 

    
            
