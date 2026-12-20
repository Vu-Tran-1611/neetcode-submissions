class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0 
        freq = defaultdict(int) 
        longest = 0  
        most = 0 
        # r - l + 1 - freq[c] > k: l += 1 

        for r in range(len(s)): 
            freq[ s[r] ] += 1 
            most = max(freq[s[r]],most) 
            while r-l+1 - most > k: 
                l += 1 
                freq[ s[l] ] -= 1  
                most = max(freq[s[r]],freq[s[l]]) 
            longest = max(longest,r-l+1) 
        
        return longest 
# k = 0 
# A A A B A B B 
# 0 1 2 3 4 5 6 
#          
# longest = max(longest,r-l+1) 