class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        
        maxSum = nums[0] 
        dp = 0 

        for n in nums: 
            dp = n + max(dp,0)
            maxSum = max(maxSum,dp) 
        
        return maxSum 