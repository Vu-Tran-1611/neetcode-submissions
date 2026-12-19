class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        buckets = [[] for i in range(len(nums) + 1 )] 
        mp = defaultdict(int) 
        for n in nums: 
            mp[n] += 1 
        
        for n,f in mp.items(): 
            buckets[f].append(n) 

        out = [] 

        for i in range(len(buckets)-1,-1,-1): 
            if buckets[i]: 
                for v in buckets[i]: 
                    out.append(v) 
                    k -= 1 
                    if k == 0: return out 
        
        return out 