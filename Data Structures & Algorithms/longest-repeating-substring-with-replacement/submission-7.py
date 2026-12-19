class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        hmap = defaultdict(int) 
        L = 0 
        res = 1 

        for R in range(len(s)): 
            hmap[s[R]] += 1 
            most = 0 
            for f in hmap.values(): 
                most = max(most,f) 
            
            if (R-L+1 - most) > k: 
                hmap[s[L]] -= 1 
                L += 1 
            res = max(res,R-L+1)
        
        return res 
