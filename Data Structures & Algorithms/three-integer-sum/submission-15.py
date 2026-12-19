class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort() 
        mp = set()
        
        for i in range(1,len(nums)-1): 
            left = 0 
            right = len(nums) - 1 
            target = - nums[i] 

            while left < i and right > i: 
                s = nums[left] + nums[right] 
                if s == target: 
                    mp.add((nums[left],nums[i],nums[right]))  
                    left += 1 
                    right -= 1 
                else: 
                    if s > target: right -= 1 
                    else: left += 1
            
        
        return list(mp) 

