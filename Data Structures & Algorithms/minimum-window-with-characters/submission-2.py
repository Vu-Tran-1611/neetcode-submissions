class Solution:
    def minWindow(self, s: str, t: str) -> str: 
        if not t: return ""
        target = defaultdict(int) 
        for c in t: 
            target[c] += 1 
        
        window = defaultdict(int) 
        l = 0
        res,resLen = [-1,-1], float('inf') 
        meet,need = 0,len(target) 

        for r in range(len(s)): 
            window[s[r]] += 1 

            if s[r] in target and window[s[r]] == target[s[r]]: 
                meet += 1 
            
            while meet == need: 
                if r - l + 1 < resLen: 
                    resLen = r - l + 1 
                    res = [l,r] 
                
                window[s[l]] -= 1 
                if s[l] in target and window[s[l]] < target[s[l]]: 
                    meet -= 1 
                
                l += 1 
        l,r = res 
        return s[l:r+1] if resLen != float("inf") else ""
