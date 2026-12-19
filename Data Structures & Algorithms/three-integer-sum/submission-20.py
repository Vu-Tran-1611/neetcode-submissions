class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort() 
        out = set() 
        for i in range(1,len(nums)-1): 
            l = 0 
            r = len(nums)-1 
            tar = -nums[i] 
            while l < i and r > i: 
                s = nums[l] + nums[r] 
                if s == tar: 
                    out.add((nums[l],nums[i],nums[r])) 
                    l += 1 
                    r -= 1
                elif s > tar: 
                    r -= 1 
                else: 
                    l += 1 
        
        return list(out)
