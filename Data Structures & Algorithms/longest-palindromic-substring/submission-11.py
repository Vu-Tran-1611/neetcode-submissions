class Solution:
    def longestPalindrome(self, s: str) -> str:
        self.maxLen = float("-inf") 
        self.out = [-1,-1]        
        def checkPalind(l,r): 
            while l >= 0 and r < len(s) and s[l] == s[r]: 
                if r - l + 1 > self.maxLen: 
                    self.maxLen = r - l + 1 
                    self.out = [l,r]
                l -= 1 
                r += 1  
        

        for i in range(len(s)): 
            checkPalind(i,i) 
            checkPalind(i,i+1) 
        
        i,j = self.out
        return s[i:j+1] 

        

