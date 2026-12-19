class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): return False

        hmapS = defaultdict(int) 
        hmapT = defaultdict(int) 

        for x in range(0,len(s)):
            hmapS[ s[x] ] += 1 
            hmapT[ t[x] ] += 1

        return hmapS == hmapT
        