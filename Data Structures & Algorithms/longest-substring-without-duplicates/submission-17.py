class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0 
        seen = set() 
        longest = float("-inf") 

        for r in range(len(s)): 

            while s[r] in seen: 
                seen.remove(s[l]) 
                l += 1 
            longest = max(longest,r-l+1)
            seen.add(s[r])

        return longest 