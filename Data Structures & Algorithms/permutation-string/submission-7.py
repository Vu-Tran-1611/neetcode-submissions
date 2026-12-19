class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool: 
        if len(s1) > len(s2): return False 
        target = [0] * 26 
        for s in s1: 
            target[ord(s) - ord("a")] += 1 
        
        l = 0 
        r = len(s1)  
        src = [0] * 26
        for i in range(r): 
            src[ ord(s2[i]) - ord("a") ] += 1 
        if src == target: return True 

        src[ ord(s2[l]) - ord("a") ] -= 1 
        l += 1 
        
        while r < len(s2): 
            src[ ord(s2[r]) - ord("a") ] += 1 
            if src == target: return True 
            src[ ord(s2[l]) - ord("a") ] -= 1
            r +=1 
            l +=1 

        return False 
