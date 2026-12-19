class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t): 
            return "" 
        
        src,tar = defaultdict(int),defaultdict(int) 

        for i in range(len(t)): 
            tar[t[i]] += 1 
        
        have,need = 0,len(tar) 
        bestWindow = float("inf") 
        out = [-1,-1]
        l = 0 
        

        for r in range(len(s)): 
            src[s[r]] += 1 

            if src[s[r]] == tar[s[r]]: have += 1 
            while have == need: 
                if r - l + 1 < bestWindow:
                    bestWindow = r - l + 1  
                    out = [l,r] 
                
                src[s[l]] -= 1 
                if src[s[l]] < tar[s[l]]: have -= 1 
                l += 1 
        
        l,r = out 
        return s[l:r+1]
                

