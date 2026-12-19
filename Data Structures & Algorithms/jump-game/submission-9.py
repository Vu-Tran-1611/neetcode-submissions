class Solution:
    def canJump(self, nums: List[int]) -> bool:
        maxJump = nums[0] 
        for i in range(1,len(nums)): 
            if maxJump < i: return False 
            maxJump = max(maxJump,i + nums[i]) 
        
        return True 