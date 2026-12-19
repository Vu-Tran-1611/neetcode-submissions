class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]: 
        temp = set()
        nums.sort() 
        for i in range(1,len(nums)-1):  
            target = -nums[i] 
            l = 0  
            r = len(nums) - 1 
            while l < i and r > i : 
                s = nums[l] + nums[r] 
                if s == target : 
                    temp.add((nums[l],nums[i],nums[r])) 
                if s > target: 
                    r-=1 
                else: l+= 1
        
        
        return list(temp)
        
