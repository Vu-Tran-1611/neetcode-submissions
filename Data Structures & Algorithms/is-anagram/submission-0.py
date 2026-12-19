from collections import defaultdict 
class Solution:
    def isAnagram(self, s: str, t: str) -> bool: 
        sourceDic = defaultdict(int)
        targetDic = defaultdict(int) 
        if len(s) != len(t): return False 
        for i in range(len(s)): 
            sourceDic[s[i]]+=1 
            targetDic[t[i]]+=1 
        
        for k,v in sourceDic.items(): 
            if sourceDic[k] != targetDic[k]: return False 
        
        return True 
