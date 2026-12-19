class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        lastIdx = {}
        for i,c in enumerate(s): 
            lastIdx[c] = i 
        
        size = 0 
        res = []
        maxSize = 0
        for i,c in enumerate(s): 
            size += 1 
            maxSize = max(maxSize,lastIdx[c])
            if i == maxSize: 
                res.append(size) 
                size = 0 
    
        return res 