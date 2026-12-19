class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        mp = defaultdict(int) 
        for i,v in enumerate(nums): 
            mp[v] += 1 
        
        maxHeap = [(-freq,v) for v,freq in mp.items()]  

        heapq.heapify(maxHeap) 

        out = []
        for _ in range(k): 
            out.append(maxHeap[0][1]) 
            heapq.heappop(maxHeap) 
        
        return out 