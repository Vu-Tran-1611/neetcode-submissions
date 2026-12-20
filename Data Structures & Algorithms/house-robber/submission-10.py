class Solution:
    def rob(self, nums: List[int]) -> int:
        # dp[i] = maximum amount to rob at house i 
        dp = [0] * len(nums)
        
        dp[0] = nums[0] 
        dp[1] = max(nums[0],nums[1]) 

        for i in range(2,len(nums)): 
            dp[i] = max(nums[i] + dp[i-2],dp[i-1]) 
        
        return dp[-1] 

