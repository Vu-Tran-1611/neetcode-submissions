class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        hmap = defaultdict(int) 
        L = 0 
        res = 0 
        for R in range(len(s)): 
            most = 0
            hmap[s[R]] += 1 
    
            for char,freq in hmap.items(): 
                most = max(most,freq) 
            
            if not (R-L+1 - most) <= k: 
                L += 1 
                hmap[s[L]] -= 1
            res = max(R-L+1,res) 
        
        return res
