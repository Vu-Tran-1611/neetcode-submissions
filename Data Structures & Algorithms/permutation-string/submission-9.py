class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2): return False 

        src = [0] * 26 
        for c in s1: 
            src[ord(c) - ord("a")] += 1 
        
        l = 0 
        r = len(s1) 
        window = [0] * 26
        for i in range(r):  
            window[ord(s2[i]) - ord("a")] += 1 
        
        if window == src: return True 
        window[ord(s2[l]) - ord("a")] -= 1
        l += 1 

        while r < len(s2): 
            window[ord(s2[r]) - ord("a")] += 1 
            if window == src: return True 
            window[ord(s2[l]) - ord("a")] -= 1
            l += 1
            r += 1 
            
        return False 
    