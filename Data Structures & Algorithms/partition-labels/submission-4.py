class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        lastIdx = {}
        for i,v in enumerate(s): 
            lastIdx[v] = i 
        
        out = [] 
        longest = 0 
        res = 0 
        for i,v in enumerate(s): 
            res += 1 
            longest = max(longest,lastIdx[v]) 
            if longest == i: 
                out.append(res) 
                res = 0 
        
        return out 
        
