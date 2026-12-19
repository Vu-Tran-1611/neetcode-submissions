class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        
        maxSum = nums[0] 
        dp = 0 

        for n in nums: 
            dp = max(n,n + dp)
            maxSum = max(maxSum,dp) 
        
        return maxSum 