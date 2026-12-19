class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        if len(stones) == 1: 
            return stones[0]

        maxHeap = [-s for s in stones] 
        heapq.heapify(maxHeap) 

        while len(maxHeap) > 1 : 
            x = -heapq.heappop(maxHeap)  
            y = -heapq.heappop(maxHeap) 
            newStone = abs(x-y) 
            if newStone != 0: 
                heapq.heappush(maxHeap,-newStone) 
        
        return -maxHeap[0] if maxHeap else 0 

