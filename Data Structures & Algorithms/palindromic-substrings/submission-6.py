class Solution:
    def countSubstrings(self, s: str) -> int:
        self.cnt = 0 

        def checkPalind(l,r): 
            while l >= 0 and r < len(s) and s[l] == s[r]: 
                l -= 1 
                r += 1 
                self.cnt += 1 
        
        for i in range(len(s)): 
            checkPalind(i,i) 
            checkPalind(i,i+1) 
        
        return self.cnt 
        