class Solution:
    def longestPalindrome(self, s: str) -> str:  

        self.start = 0 
        self.longest = 1 

        def checkPalin(l,r): 
            while l >= 0 and r < len(s) and s[l] == s[r]:  
                if r - l + 1 > self.longest: 
                    self.longest = r - l + 1 
                    self.start = l
                l -= 1 
                r += 1 
        
        for i in range(len(s)): 
            checkPalin(i,i) 
            checkPalin(i,i+1) 
        
        return s[self.start: self.start + self.longest]