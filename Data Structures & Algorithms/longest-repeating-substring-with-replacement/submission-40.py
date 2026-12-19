class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        longest = 1 
        l = 0 
        mp = defaultdict(int)
        most = 0 
        for r in range(len(s)):  
            
            mp[s[r]] += 1  
            most = max(most,mp[s[r]]) 

            if r - l + 1 - most > k :  
                mp[s[l]] -= 1 
                l += 1  

            longest = max(longest,r - l + 1) 

        return longest 