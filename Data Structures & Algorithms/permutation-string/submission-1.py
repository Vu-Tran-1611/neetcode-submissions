class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) < len(s2): return False 
        freq = [0] * 26 
        hset = set()
        for c in s1: 
            freq[ord(c) - ord('a')]+=1 
         
        hset.add(tuple(freq)) 

        L = 0
        R = len(s1)-1 

        freq = [0] * 26 
        for i in range(0,R+1): 
            freq[ord(s2[i]) - ord('a')]+=1 
        if tuple(freq) in hset: return True 

        freq[ord(s2[L]) - ord('a') ] -= 1 
        L = 1 
        R += 1 
        while R in range(len(s2)): 
            freq[ord(s2[R]) - ord('a') ] += 1  
            if tuple(freq) in hset: return True 
            freq[ord(s2[L]) - ord('a') ] -= 1 
            L+=1 
            R+=1 
        
        return False
            