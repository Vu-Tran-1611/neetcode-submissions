class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t): return "" 
        tar = defaultdict(int) 
        src = defaultdict(int)
        for c in t: 
            tar[c] += 1 
        
        have,need = 0,len(tar) 
        maxLen = float("inf") 
        out = [-1,-1] 
        l = 0 

        for r in range(len(s)): 
            char = s[r] 
            src[char] += 1 
            if char in tar and tar[char] == src[char]: 
                have += 1 
            
            while have == need: 
                if r - l + 1 < maxLen: 
                    maxLen = r - l + 1 
                    out = [l,r]
                
                src[s[l]] -= 1 
                if s[l] in tar and src[s[l]] < tar[s[l]]: 
                    have -= 1 
                l += 1 

        i,j = out 
        return s[i:j+1] 