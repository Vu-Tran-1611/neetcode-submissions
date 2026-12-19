class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        maxHeap = [-v for v in stones] 
        heapq.heapify(maxHeap) 
        while len(maxHeap) > 1: 
            v1,v2 = -heapq.heappop(maxHeap),-heapq.heappop(maxHeap) 
            heapq.heappush(maxHeap,-(v1-v2)) 
        
        return -maxHeap[0]  

