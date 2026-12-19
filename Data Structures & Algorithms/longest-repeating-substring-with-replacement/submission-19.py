class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        mp = defaultdict(int)
        most = 0 
        l = 0 
        res = 0 
        for r in range(len(s)): 
            mp[s[r]] += 1 
            most = max(mp[s[r]] ,most) 

            while r-l+1 - most > k: 
                mp[s[l]] -= 1 
                most = max(mp.get(s[r],0) ,most)  
                l += 1 
            
            res = max(res,r-l+1)

        
        return r-l + 1 