class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0 
        seen = set() 
        out = 0
        for r in range(0,len(s)): 
            while seen and s[r] in seen: 
                seen.remove(s[l]) 
                l += 1 

            seen.add(s[r])
            out = max(out,r-l+1) 
        
        return out 



