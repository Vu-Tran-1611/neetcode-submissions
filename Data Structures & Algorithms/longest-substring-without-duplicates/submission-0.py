class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        L = 0 
        longest = 0 
        for R in range(0, len(s)):  
            while s[R] in seen: 
                seen.remove(s[L]) 
                L+=1 
            
            seen.add(s[R])
            longest = max(R-L + 1 ,longest)
        

        return longest 

