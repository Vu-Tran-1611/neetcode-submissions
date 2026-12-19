class Solution: 
    def longestPalindrome(self, s: str) -> str: 
        self.bestLeft = 0 
        self.size = 1 
        def checkPalind(l,r): 
            while l >= 0 and r < len(s) and s[l] == s[r]: 
                if r - l + 1 > self.size: 
                    self.size = r - l + 1 
                    self.bestLeft = l  
        
                l -= 1 
                r += 1 
        for i in range(len(s)): 
            checkPalind(i,i) 
            checkPalind(i,i+1) 

        return s[self.bestLeft:self.bestLeft + self.size] 
    
