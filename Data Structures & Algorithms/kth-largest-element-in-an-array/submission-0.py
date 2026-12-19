class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        minHeaps =[]
        for n in nums: 
            heapq.heappush(minHeaps,n) 
            if len(minHeaps) > k: 
                heapq.heappop(minHeaps) 
        
        return minHeaps[0] 

