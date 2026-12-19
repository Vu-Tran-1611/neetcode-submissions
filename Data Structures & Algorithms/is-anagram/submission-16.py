class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): return False 

        mp1,mp2 = defaultdict(int),defaultdict(int) 

        for i in range(len(s)): 
            mp1[s[i]] += 1 
            mp2[t[i]] += 1 
        
        return mp1 == mp2 
        