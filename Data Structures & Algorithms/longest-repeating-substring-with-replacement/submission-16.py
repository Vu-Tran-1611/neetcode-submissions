class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        most = 0 
        l = 0 
        freq = defaultdict(int) 
        longest = 0 
        for r in range(len(s)): 
            freq[s[r]] += 1 
            most = max(most,freq[ s[r] ] ) 
            while r-l+1 - most > k: 
                freq[s[l]] -= 1 
                l += 1 
                # most = max(most,freq[ s[l] ] ) 
            
            longest = max(r-l+1,longest)
            
        return longest