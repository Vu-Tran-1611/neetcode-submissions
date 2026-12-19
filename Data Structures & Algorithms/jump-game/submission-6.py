class Solution:
    def canJump(self, nums: List[int]) -> bool:
        furthest = 0 

        for i,v in enumerate(nums): 
            if i > furthest: return False 
            furthest = max(furthest,i+v)
        return True 