class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hmap = defaultdict(int)

        for n in nums: 
            hmap[n] += 1
        
        heap = [] 

        for v,fre in hmap.items(): 
            heapq.heappush(heap,(fre,v)) 

            if len(heap) > k: 
                heapq.heappop(heap) 
        
        out = [] 
        for v in heap: 
            out.append(v[1])
        return out