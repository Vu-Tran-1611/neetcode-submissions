class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        buckets = [ [] for i in range(len(nums) + 1)  ] 
        hmap = defaultdict(int)

        for i,v in enumerate(nums): 
            hmap[v] += 1 
        
        for v,freq in hmap.items(): 
            buckets[freq].append(v) 
    
        out = []
        for i in range(len(buckets)-1,0,-1): 
            if len(buckets[i]) > 0:  
                for v in buckets[i]: 
                    out.append(v) 
                    k-=1 
                    if k == 0: return out
        
        return out 
    
