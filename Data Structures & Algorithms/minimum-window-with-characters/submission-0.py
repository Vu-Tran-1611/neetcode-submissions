class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t == "" : return "" 
        curr,target = defaultdict(int),defaultdict(int)
        for c in t: 
            target[c] +=1 
        
        have,need = 0,len(target) 
        res,resLen = [-1,-1],float("inf") 
        l = 0 
        
        for r in range(len(s)): 
            curr[s[r]] += 1 

            if s[r] in target and target[s[r]] == curr[s[r]]: 
                have +=1 
             
            while have == need:  
                if r - l + 1 < resLen: 
                    resLen = r - l + 1
                    res = [l,r] 

                curr[s[l]] -= 1
                if s[l] in target and curr[s[l]] < target[s[l]]: 
                    have -= 1 
                l += 1
        l,r = res 
        return s[l:r+1] if resLen != float("inf") else ""




            
