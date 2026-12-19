class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hmap = {} 
        for i,v in enumerate(nums): 
            hmap[v] = 1 + hmap.get(v,0) 
        
        heap = [] 

        for key,fre in hmap.items(): 
            heapq.heappush(heap,(fre,key)) 
            if len(heap) > k: 
                heapq.heappop(heap) 
        

        out = [v[1] for v in heap] 
        return out 