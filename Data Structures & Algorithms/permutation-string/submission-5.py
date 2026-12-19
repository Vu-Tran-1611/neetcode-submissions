class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2): return False 

        target_freq = [0] * 26 

        for c in s1: 
            target_freq[ ord(c) - ord('a') ] += 1 

        # Build Initial Window         
        L = 0 
        R = len(s1)-1 

        freq = [0] * 26
        for i in range(R+1): 
            freq[ ord(s2[i]) - ord('a') ] += 1 
        
        if freq == target_freq: return True 
        freq[ ord(s2[L]) - ord('a') ] -= 1 

        # Slide window
        L += 1 
        R += 1 

        while R < len(s2): 
            freq[ ord(s2[R]) - ord('a') ] += 1 
            if freq == target_freq: return True 
            freq[ ord(s2[L]) - ord('a') ] -= 1 
            R += 1
            L += 1
        
        return False 
            