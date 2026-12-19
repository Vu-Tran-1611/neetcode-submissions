class MedianFinder:

    def __init__(self):
        self.smallest = [] # maxHeap 
        self.largest = [] # minHeap 

    def addNum(self, num: int) -> None:
        heapq.heappush(self.smallest,-num) 
        if self.smallest and self.largest and self.largest[0] < -self.smallest[0]: 
            x = -heapq.heappop(self.smallest) 
            heapq.heappush(self.largest,x) 
        
        if len(self.smallest) - len(self.largest) > 1: 
            x = -heapq.heappop(self.smallest) 
            heapq.heappush(self.largest,x) 
        
        if len(self.largest) - len(self.smallest) > 1:
            x = heapq.heappop(self.largest) 
            heapq.heappush(self.smallest,-x) 

    def findMedian(self) -> float:
        if len(self.smallest) > len(self.largest): return -self.smallest[0] 
        if len(self.largest) > len(self.smallest): return self.largest[0]  
        return (self.largest[0] + -self.smallest[0]) / 2 

        