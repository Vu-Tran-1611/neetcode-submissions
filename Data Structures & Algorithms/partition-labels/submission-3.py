class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        lastIdx = {} 

        for i,v in enumerate(s): 
            lastIdx[v] = i 
        
        out = [] 
        size = 0 
        furthest = 0 

        for i,v in enumerate(s): 
            size += 1  
            furthest = max(furthest,lastIdx[v])
            if furthest == i: 
                out.append(size)
                size = 0 
        
        return out 