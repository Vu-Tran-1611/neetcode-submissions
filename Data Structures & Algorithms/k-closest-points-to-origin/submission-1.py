class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        dist = [] 
        for i,p in enumerate(points): 
            heapq.heappush(dist ,( -( p[0]**2 + p[1]**2 ), i )) 
            if len(dist) > k: 
                heapq.heappop(dist) 
        
        output = [ points[d[1]] for d in dist ] 

        return output 



