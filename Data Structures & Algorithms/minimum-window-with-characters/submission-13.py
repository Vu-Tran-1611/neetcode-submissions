class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t): 
            return "" 
        
        src = defaultdict(int) 
        tar = defaultdict(int) 

        for c in t: tar[c] += 1 

        have, need = 0,len(tar) 
        l = 0 
        out = [-1,-1] 
        bestLen = float("inf")
        for r in range(len(s)): 
            src[s[r]] += 1 
            if src[s[r]] == tar[s[r]]: have += 1             

            while have == need: 
                if r - l + 1 < bestLen: 
                    bestLen = r - l + 1 
                    out = [l,r] 
                src[s[l]] -= 1  
                if tar[s[l]] > src[s[l]]: 
                    have -= 1 
                l += 1 
        
        l,r = out 
        return s[l:r+1] 


