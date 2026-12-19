class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower() 
        clean = ""
        for c in s:  
            if ord("0") <= ord(c) <= ord("9") or ord("a") <= ord(c) <=ord("z"): 
                clean += c 
        l = 0
        r = len(clean)-1 
        while l < r: 
            if clean[l] != clean[r]: return False 
            l += 1 
            r -= 1 
            
        return True 
