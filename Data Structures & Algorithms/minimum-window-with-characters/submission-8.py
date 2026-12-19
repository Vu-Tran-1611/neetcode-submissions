class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t): return "" 
        src = defaultdict(int) 
        tar = defaultdict(int) 
        for c in t: 
            tar[c] += 1 
        have,need = 0,len(tar) 
        res = [-1,-1] 
        resLen = float("inf") 
        l = 0 

        for r in range(len(s)): 
            char = s[r] 
            src[char] += 1
            if char in tar and src[char] == tar[char]: 
                have += 1 
            
            while have == need: 
                if r - l + 1 < resLen: 
                    resLen = r - l + 1 
                    res = [l,r] 
                
                src[s[l]] -= 1  
                
                if s[l] in tar and src[s[l]] < tar[s[l]]: 
                    have -= 1 
                
                l += 1 
        i,j = res
        return s[i:j+1] 

