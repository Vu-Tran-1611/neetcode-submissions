class Solution:
    def canJump(self, nums: List[int]) -> bool:
        pos = 0 
        cnt = 0 
        while pos < len(nums): 
            pos += nums[pos] 
            cnt += 1 
            
            if cnt > len(nums): break 

        if pos >= len(nums)-1: 
            return True 
        
        return False 
