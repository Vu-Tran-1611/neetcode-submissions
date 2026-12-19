class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2): 
            return False 
        freq = [0] * 26 

        for s in s1: 
            freq[ord(s) - ord('a')] += 1 
        
        target_freq = freq

        freq = [0] * 26 
        L = 0 
        R = len(s1)-1 
        for i in range(R+1): 
            freq[ord(s2[i])- ord('a')] += 1 
        if freq == target_freq: return True 

        freq[ord(s2[L]) - ord('a') ] -= 1 
        L = 1 
        R += 1 
        while R in range(len(s2)): 
            freq[ord(s2[R]) - ord('a') ] += 1 
            if freq == target_freq: return True 
            freq[ord(s2[L]) - ord('a')]  -= 1 
            L += 1 
            R += 1 
            
        return False 

        
