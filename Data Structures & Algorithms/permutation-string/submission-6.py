class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:  
        if len(s1) > len(s2): return False 
        target = defaultdict(int) 
        for c in s1: 
            target[c] += 1 
        
        current = defaultdict(int) 

        for r in range(0,len(s1)): 
            current[s2[r]] += 1 
        if current == target: return True 

        l = 0
        r = len(s1) 
        
        while r < len(s2): 
            current[s2[r]] += 1 
            current[s2[l]] -= 1 
            if current[s2[l]] == 0: 
                del current[s2[l]]
            if current == target: return True 
            l += 1 
            r += 1 
        
        return False 
            
