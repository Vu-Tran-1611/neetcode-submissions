class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t): return "" 

        target = defaultdict(int) 
        for c in t: 
            target[c] += 1 
        
        have,need = 0,len(target) 
        l = 0 
        out = [-1,-1]
        maxLen = float('inf')
        src = defaultdict(int) 

        for r in range(len(s)):  
            char = s[r]
            src[char] += 1 

            if char in target and src[char] == target[char]: 
                have += 1 
            
            while have == need:  
                if r - l + 1 < maxLen: 
                    maxLen = r - l + 1 
                    out = [l,r]  
                src[s[l]] -= 1 
                if s[l] in target and src[s[l]] < target[s[l]]: 
                    have -= 1 
                l += 1     

        l,r = out 
        return s[l:r+1] 
