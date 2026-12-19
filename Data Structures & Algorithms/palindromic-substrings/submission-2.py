class Solution:
    def countSubstrings(self, s: str) -> int: 
        n = len(s)
        self.cnt = 0 
        def checkPalindrome(l,r): 
            while l >= 0 and r < n and s[l] == s[r]: 
                self.cnt += 1
                l -= 1 
                r += 1 
        for i in range(n):  
            checkPalindrome(i,i)
            checkPalindrome(i,i+1)
        
        return self.cnt 

