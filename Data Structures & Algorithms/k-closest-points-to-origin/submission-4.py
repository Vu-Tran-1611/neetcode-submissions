class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        distances = []
        for i,(x1,x2) in enumerate(points): 
            distances.append(( - (x1**2 + x2**2),i )) 
        
        heapq.heapify(distances)

        while len(distances) > k: 
            heapq.heappop(distances) 
        
        out = []
        for dist,i in distances: 
            out.append(points[i]) 
        
        return out 
