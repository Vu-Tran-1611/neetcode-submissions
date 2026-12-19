class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): return False 
        mpS = defaultdict(int)  
        mpT = defaultdict(int)
        for i in range(len(s)): 
            mpS[s[i]] += 1 
            mpT[t[i]] += 1 
        
        return mpS == mpT 