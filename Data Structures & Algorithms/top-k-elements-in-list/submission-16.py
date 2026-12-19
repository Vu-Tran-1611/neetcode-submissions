class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        mp = defaultdict(int) 
        for n in nums: 
            mp[n] += 1 
        
        minHeap = []
        
        for v,freq in mp.items(): 
            heapq.heappush(minHeap,(freq,v))  

            if len(minHeap) > k: 
                heapq.heappop(minHeap) 
        
        return [v for freq,v in minHeap]


