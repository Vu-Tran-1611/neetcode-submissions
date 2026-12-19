class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k = k 
        self.minHeap = nums 
        heapq.heapify(self.minHeap)  # O(n)
        while len(self.minHeap) > self.k: 
            heapq.heappop(self.minHeap)

    def add(self, val: int) -> int:
        heapq.heappush(self.minHeap,val) #O(logk)
        if len(self.minHeap) > self.k: 
            heapq.heappop(self.minHeap) #O(logk)
        
        return self.minHeap[0] 

