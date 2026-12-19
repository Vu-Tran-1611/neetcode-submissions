class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        furthest = {} 

        for i,v in enumerate(s): 
            furthest[v] = i 
        
        longest = 0
        res = 0
        out = []
        
        for i,v in enumerate(s): 
            longest = max(longest,furthest[v]) 
            res +=1 
            if longest == i:  
                out.append(res)
                res = 0  

        return out 