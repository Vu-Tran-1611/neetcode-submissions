class Solution:
    def rob(self, nums: List[int]) -> int: 
        n = len(nums)
        if n == 1: return nums[0] 
        if n == 2: return max(nums[0],nums[1]) 
        if n == 3: return max(nums[0],nums[1],nums[2])
        
        dp = [0] * n 
        dp[1] = nums[1] 
        dp[2] = max(nums[1],nums[2])

        for i in range(3,n): 
            dp[i] = max(dp[i-1],dp[i-2] + nums[i]) 
        
        dp[0] = max(dp[n-1],dp[n-2] + nums[0])  

        return dp[0]
        