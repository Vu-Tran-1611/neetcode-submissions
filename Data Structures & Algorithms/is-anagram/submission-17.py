class Solution:
    def isAnagram(self, s: str, t: str) -> bool: 
        if len(s) != len(t): return False 
        first = defaultdict(int) 
        sec = defaultdict(int) 
        for i in range(len(s)): 
            first[s[i]] += 1 
            sec[t[i]] += 1 
        
        return first == sec 