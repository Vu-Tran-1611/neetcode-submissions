class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): return False 
        src = {} 
        tar = {} 

        for i in range(len(s)): 
            src[s[i]] = 1 + src.get(s[i],0) 
            tar[t[i]] = 1 + tar.get(t[i],0) 
        
        return src == tar 