class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        lastIdx = {} 
        for i,c in enumerate(s): 
            lastIdx[c] = i 
        
        res = []
        furthest = 0
        size = 0
        for i,c in enumerate(s): 
            size += 1 
            furthest = max(furthest,lastIdx[c]) 
            if furthest == i: 
                res.append(size)  
                size = 0

        return res 