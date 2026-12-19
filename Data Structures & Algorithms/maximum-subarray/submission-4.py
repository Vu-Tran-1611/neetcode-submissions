class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        res = nums[0] 
        maxSum = 0
        for n in nums: 
            maxSum = n + max(0,maxSum) 
            res = max(res,maxSum) 
        
        return res 
        