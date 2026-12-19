class MedianFinder:

    def __init__(self):
        self.smaller = [] # max heap
        self.larger = [] # min heap

    def addNum(self, num: int) -> None:
        heapq.heappush(self.smaller,-num) 
        if self.larger and self.smaller and self.larger[0] < -self.smaller[0]: 
            x = -heapq.heappop(self.smaller) 
            heapq.heappush(self.larger,x) 

        if len(self.larger) - len(self.smaller) > 1:  
            x = heapq.heappop(self.larger) 
            heapq.heappush(self.smaller,-x)  
        
        if len(self.smaller) - len(self.larger) > 1: 
            x = -heapq.heappop(self.smaller) 
            heapq.heappush(self.larger,x) 

    def findMedian(self) -> float:
        
        if len(self.smaller) > len(self.larger): 
            return -self.smaller[0] 
        if len(self.larger) > len(self.smaller): 
            return self.larger[0]
        
        return (-self.smaller[0] + self.larger[0]) / 2 
        