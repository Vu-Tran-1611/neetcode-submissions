class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0 
        seen = set() 
        longest = 0 
        for r in range(0,len(s) - 1 ): 
            if s[r] in seen: 
                while s[l] in seen: 
                    seen.remove(s[l]) 
                    l += 1  
            seen.add(s[r]) 

            longest = max(longest, r-l+1 )

        return longest 

