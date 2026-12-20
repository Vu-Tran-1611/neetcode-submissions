class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        flag = nums[0] 
        for i in range(1,len(nums)): 
            if nums[i] == flag: return True 
            flag = nums[i]
        return False 


