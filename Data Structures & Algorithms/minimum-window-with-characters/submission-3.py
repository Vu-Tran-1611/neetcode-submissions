class Solution:
    def minWindow(self, s: str, t: str) -> str: 
        target = defaultdict(int) 
        for c in t: 
            target[c] += 1 
        
        src = defaultdict(int) 
        res,resLen = [-1,-1],float("inf") 
        have,need = 0,len(target) 
        l = 0 
        
        for r in range(len(s)): 
            char = s[r]
            src[char] += 1 

            if char in target and target[char] == src[char]: 
                have += 1 
            
            while have == need: 
                if r - l + 1 < resLen: 
                    resLen = r - l + 1 
                    res = [l,r] 
                
                src[s[l]] -= 1 
                if s[l] in target and src[s[l]] < target[s[l]]: 
                    have -= 1 

                l += 1 
        l,r = res
        return s[l:r+1] if resLen != float("inf") else ""


