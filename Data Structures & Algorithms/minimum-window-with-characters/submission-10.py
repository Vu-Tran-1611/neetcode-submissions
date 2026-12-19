class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t): return "" 

        l = 0
        out = [-1,-1] 
        minLen = float("inf")
        tar = defaultdict(int) 
        src = defaultdict(int) 
        for c in t: 
            tar[c] += 1 

        have,need = 0,len(tar)

        for r in range(len(s)): 
            char = s[r]  
            src[char] += 1 
            if char in tar and tar[char] == src[char]: 
                have += 1  
            
            while have == need: 
                if r - l + 1 < minLen: 
                    minLen = r - l + 1 
                    out = [l,r] 
                
                char = s[l] 
                src[char] -= 1 
                
                if char in tar and tar[char] > src[char]: 
                    have -= 1 
                
                l += 1 

        l,r = out 
        return s[l:r+1] 

