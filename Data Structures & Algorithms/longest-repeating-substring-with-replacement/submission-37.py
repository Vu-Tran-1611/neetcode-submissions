class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        L = 0 
        mp = defaultdict(int)
        most = 0 
        longest = 1

        for R in range(len(s)):  
            mp[s[R]] += 1 
            most = max(most,mp[s[R]]) 
            
            if R-L+1 - most > k: 
                mp[s[L]] -= 1 
                L += 1 
            
            longest = max(longest,R-L+1) 
        
        return longest 