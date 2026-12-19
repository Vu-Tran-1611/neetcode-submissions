class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]: 
        bucket = [[] for _ in range(len(nums)+1)]
        
        mp = defaultdict(int) 
        for n in nums: 
            mp[n] += 1 
        
        for val,freq in mp.items():  
            bucket[freq].append(val) 
        
        output = []
        for freq in range(len(bucket)-1,-1,-1): 
            if bucket[freq]:  
                for v in bucket[freq]:  
                    k-= 1 
                    output.append(v)
                    if k == 0: return output  
        return output 
