class MedianFinder:

    def __init__(self):
        self.maxHeap = [] # smaller value 
        self.minHeap = [] # larger value 

    def addNum(self, num: int) -> None:
        heapq.heappush(self.maxHeap,-num) 
        if self.maxHeap and self.minHeap and -self.maxHeap[0] > self.minHeap[0]: 
            x = -heapq.heappop(self.maxHeap)  
            heapq.heappush(self.minHeap,x) 
        
        if len(self.maxHeap) - len(self.minHeap) > 1: 
            x = -heapq.heappop(self.maxHeap)  
            heapq.heappush(self.minHeap,x)  
        
        if len(self.minHeap) - len(self.maxHeap) > 1: 
            x = heapq.heappop(self.minHeap)  
            heapq.heappush(self.maxHeap,-x)  

    def findMedian(self) -> float:
        if len(self.maxHeap) == len(self.minHeap): 
            return (-self.maxHeap[0] + self.minHeap[0]) / 2 
        if len(self.maxHeap) > len(self.minHeap): 
            return -self.maxHeap[0] 
        else: 
            return self.minHeap[0]
        