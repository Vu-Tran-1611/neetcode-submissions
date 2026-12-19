class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hmap = defaultdict(int)

        for n in nums: 
            hmap[n] += 1 
        
        buckets = [ [] for i in range(len(nums) + 1) ]
 
        for v,freq in hmap.items(): 
            buckets[freq].append(v) 

        
        out = [] 

        for i in range(len(buckets)-1, 0, -1 ): 
            for v in buckets[i]: 
                out.append(v) 
                if len(out) == k: return out 
        
        return out 