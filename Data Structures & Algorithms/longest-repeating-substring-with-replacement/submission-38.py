class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0 
        most = 0 
        mp = defaultdict(int)
        longest = 0 
        for r in range(0,len(s)): 
            mp[ s[r] ] += 1 
            most = max(most,mp[ s[r] ]  )
            if r-l+1 - most > k: 
                mp[s[l]] -= 1
                l += 1 
            longest = max(longest,r-l+1) 
        
        return longest 