class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        cur = 0 
        res = nums[0] 

        for n in nums: 
            cur = n + max(cur,0) 
            res = max(res,cur) 
        
        return res 