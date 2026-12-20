class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean = ""  
        s = s.lower()
        for c in s: 
            if ((ord('a') <= ord(c) <= ord('z')) or (ord('A') <= ord(c) <= ord('Z'))
            or (ord('1') <= ord(c) <= ord('9'))): 
                clean += c

  

        l = 0 
        r = len(clean) - 1  

        while l < r: 
            if clean[l] != clean[r]: return False  
            l += 1 
            r -= 1 
        
        return True 