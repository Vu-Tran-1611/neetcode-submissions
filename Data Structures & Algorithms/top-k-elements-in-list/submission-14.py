class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        buckets = [[] for _ in range(len(nums) + 1)] 

        mp = defaultdict(int)
        for i,v in enumerate(nums): 
            mp[v] += 1 
        
        for v,freq in mp.items(): 
            buckets[freq].append(v) 
        
        out = []
        for i in range(len(buckets)-1,-1,-1): 
            if buckets[i]: 
                for v in buckets[i]: 
                    out.append(v) 
                    k -= 1 
                if k == 0: return out 
        
        return out 
        
