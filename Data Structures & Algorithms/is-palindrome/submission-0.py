class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = "".join(c for c in s if c.isalnum()).lower()
        head = 0 
        tail = len(s)-1  
        for i in range(len(s)): 
            if s[head] != s[tail]: return False 
            head+=1 
            tail-=1 
        return True