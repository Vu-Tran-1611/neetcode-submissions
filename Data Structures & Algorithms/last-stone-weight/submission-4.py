class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        maxHeap = [-s for s in stones] 
        heapq.heapify(maxHeap) 

        while len(maxHeap) > 1:   
            s1,s2 = -heapq.heappop(maxHeap),-heapq.heappop(maxHeap) 
            newStone = s1-s2  
            if newStone: 
                heapq.heappush(maxHeap,-newStone)

        return -maxHeap[0] if len(maxHeap) else 0
