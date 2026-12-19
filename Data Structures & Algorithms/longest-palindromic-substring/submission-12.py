class Solution:
    def longestPalindrome(self, s: str) -> str: 
        self.res = [] 
        self.longest = 0
        def expand(l,r):  
            while l >= 0 and r < len(s) and s[l] == s[r]:  
                if r - l + 1 > self.longest: 
                    self.longest = r - l + 1 
                    self.res = [l,r]
                l -= 1 
                r += 1 
        
        for i in range(len(s)): 
            expand(i,i) 
            expand(i,i+1) 
        
        i,j = self.res
        return s[i:j+1] 
    

