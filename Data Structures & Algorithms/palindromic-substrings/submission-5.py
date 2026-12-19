class Solution:
    def countSubstrings(self, s: str) -> int: 
        def checkPalin(L,R): 
            while L >=0 and R < len(s): 
                if s[L] != s[R]: return 
                L -= 1 
                R += 1 
                self.cnt += 1 
            return 
        
        self.cnt = 0
        for i in range(len(s)): 
            checkPalin(i,i) 
            checkPalin(i,i+1) 
        
        return self.cnt 