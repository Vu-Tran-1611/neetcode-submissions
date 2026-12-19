class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        # dp[i] = maximum subarray ending at i, including nums[i]

        dp = [None for _ in range(len(nums))]
        dp[0] = nums[0] 

        for i in range(1,len(nums)): 
            dp[i] = max(dp[i-1] + nums[i],nums[i]) 
        
        return max(dp) 

