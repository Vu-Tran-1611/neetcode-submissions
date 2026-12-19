class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        mp = defaultdict(int) # Val : Freq 

        for n in nums: 
            mp[n] += 1 

        buckets = [[] for i in range(len(nums)+1)]

        for v,f in mp.items(): 
            buckets[f].append(v) 
        
        out = []
        for f in range(len(buckets)-1,-1,-1): 
            if buckets[f]: 
                for v in buckets[f]: 
                    out.append(v) 
                    k-=1 
                    if (k == 0): return out 
        
        return out 


