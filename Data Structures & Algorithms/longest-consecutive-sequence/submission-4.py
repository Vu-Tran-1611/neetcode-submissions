class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hmap = defaultdict(int) 
        res = 0 

        for n in nums: 
            if hmap[n] == 0: 
                hmap[n] = hmap[n-1] + hmap[n+1] + 1 
                hmap[n - hmap[n-1]] = hmap[n] 
                hmap[n + hmap[n+1]] = hmap[n] 
                res = max(res,hmap[n]) 
        return res 