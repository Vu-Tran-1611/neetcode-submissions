class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        dist = [] 
        for index,pair in enumerate(points): 
            heapq.heappush(dist ,(-math.sqrt(pair[0]**2 + pair[1]**2),index))
            if len(dist) > k: 
                heapq.heappop(dist)  
        
        out = [points[v[1]] for v in dist] 

        return out 