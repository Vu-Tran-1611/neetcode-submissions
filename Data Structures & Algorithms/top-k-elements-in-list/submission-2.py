import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hmap = {} 
        for i in nums: 
            hmap[i] = 1 + hmap.get(i,0) 
        
        heap = [] 

        for key,freq in hmap.items(): 
            heapq.heappush(heap,(freq,key)) 
            if len(heap) > k: 
                heapq.heappop(heap) 
        
        out = []

        for tup in heap: 
            out.append(tup[1]) 
        
        return out 