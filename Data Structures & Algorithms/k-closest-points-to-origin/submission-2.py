class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        maxHeap = [] 
        for i,(p1,p2) in enumerate(points): 
            dist = p1 ** 2 + p2 **2 
            maxHeap.append((-dist,i)) 
        
        heapq.heapify(maxHeap) 

        while len(maxHeap) > k: 
            heapq.heappop(maxHeap) 
        
        return [points[i] for d,i in maxHeap]

