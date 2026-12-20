class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()  
        out = []
        for i in range(1,len(nums)-1): 
            l = 0 
            r = len(nums) - 1 
            target = -nums[i]
            
            while l < i and r > i:  
                s = nums[l] + nums[r] 
                if s == target: 
                    out.append([nums[l],nums[i],nums[r]])  
                    l += 1 
                    r -= 1 
                else: 
                    if s > target: r -= 1
                    else: l += 1 
        
        return out 
            