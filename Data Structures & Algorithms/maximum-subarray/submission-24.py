class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        # dp[i] = maximum subarray ending at i, including nums[i]

        dp = [nums[i] for i in range(len(nums))]
       

        for i in range(1,len(nums)): 
            dp[i] = max(dp[i-1] + nums[i],nums[i]) 
        
        return max(dp) 

