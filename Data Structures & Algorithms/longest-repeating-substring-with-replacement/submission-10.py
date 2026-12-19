class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        hmap = defaultdict(int)
        l = 0  
        longest = 1 
        for r in range(len(s)): 
            hmap[s[r]] += 1 
            most = 0 
            for f in hmap.values(): 
                most = max(most,f) 

            while (r-l+1) - most > k: 
                hmap[s[l]] -= 1 
                l += 1 

            longest = max(longest, r-l+1 )
        
        return longest 
        
