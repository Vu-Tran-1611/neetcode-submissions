class Solution:
    def canJump(self, nums: List[int]) -> bool:
        longest = 0 

        for i,v in enumerate(nums): 
            if i > longest: return False 
            longest = max(longest,i + nums[i])
        return True 