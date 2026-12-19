class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hmap = {} 
        buckets = [ [] for i in range(len(nums)+1) ] 
        
        for n in nums: 
            hmap[n] = 1 + hmap.get(n,0) 
        
        for key,fre in hmap.items(): 
            buckets[fre].append(key) 
        

        out = [] 

        for idx in range( len(buckets)-1,0,-1): 
            if buckets[idx]: 
                for v in buckets[idx]: 
                    out.append(v)
                    if len(out) == k: return out
        
        return out 

        

