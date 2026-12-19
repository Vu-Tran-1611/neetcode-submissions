class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): return False 
        hmapS = defaultdict(int)
        hmapT = defaultdict(int)
        
        for i in range(0,len(s)):
            hmapS[ s[i] ] += 1 
            hmapT[ t[i] ] += 1 
        
        return hmapS == hmapT