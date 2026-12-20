class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hmap = {} 

        for i,v in range(0,len(nums)): 
            diff = target - n
            if diff in hmap: return [hmap[diff],i] 
            hmap[v] = i 
        