class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        dist = []

        for i,(x1,x2) in enumerate(points):  
            d = x1**2 + x2**2 
            dist.append((-d,i))
        
        heapq.heapify(dist) 

        while len(dist) > k: 
            heapq.heappop(dist)
        
        out = []
        for dis,idx in dist: 
            out.append(points[idx]) 
        
        return out 