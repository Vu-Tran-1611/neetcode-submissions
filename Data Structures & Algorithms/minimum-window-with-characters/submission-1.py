class Solution:
    def minWindow(self, s: str, t: str) -> str: 
        if len(t) == 0 : return ""
        target = defaultdict(int) 
        for c in t: 
            target[c] += 1 

        have,need = 0,len(target)

        l = 0 
        window = defaultdict(int) 
        res, resLen = [-1,-1], float("inf")

        for r in range(len(s)): 
            window[s[r]] += 1 

            if s[r] in target and window[s[r]] == target[s[r]]: 
                have += 1 
            
            while have == need: 
                if r - l + 1 < resLen: 
                    resLen = r - l + 1 
                    res = [l,r] 
                
                window[s[l]] -= 1 
                if s[l] in target and window[s[l]] < target[s[l]]: 
                    have -= 1 
        
                l += 1 
        l,r = res 
        return s[l:r+1] if resLen != float("inf") else ""

                


