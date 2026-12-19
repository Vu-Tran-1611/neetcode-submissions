class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        res = nums[0] 
        currSum = 0 
        for n in nums: 
            currSum = n + max(currSum,0) 
            res = max(res,currSum) 
        
        return res 