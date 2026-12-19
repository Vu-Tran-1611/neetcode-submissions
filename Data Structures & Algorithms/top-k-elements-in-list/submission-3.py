class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        buckets = [[] for i in range(len(nums)+1) ] 
        hmap = {}
        for v in nums: 
            hmap[v] = 1 + hmap.get(v,0) 
        
        for key,freq in hmap.items(): 
            buckets[freq].append(key) 
        
        out = []
        for j in range(len(buckets)-1,0,-1): 
            for num in buckets[j]: 
                out.append(num) 
                if len(out) == k: 
                    return out 
