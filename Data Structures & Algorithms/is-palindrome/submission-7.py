class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower() 
        clean = [] 

        for c in s: 
            if ord('a') <= ord(c) <= ord('z') or ord('0') <= ord(c) <= ord('9'): 
                clean.append(c) 
            
        
        left = 0 
        right = len(clean)-1

        while left < right: 
            if clean[left] != clean[right]: return False 
            left += 1 
            right -= 1 
            
        return True 