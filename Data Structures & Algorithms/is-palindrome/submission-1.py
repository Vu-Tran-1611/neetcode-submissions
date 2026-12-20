class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean = ""  
        s = s.lower()
        for c in s: 
            if 0 <= ord(c)-ord('a') <= 26: 
                clean += c

        print(clean)

        l = 0 
        r = len(clean) - 1  

        while l < r: 
            if clean[l] != clean[r]: return False  
            l += 1 
            r -= 1 
        
        return True 