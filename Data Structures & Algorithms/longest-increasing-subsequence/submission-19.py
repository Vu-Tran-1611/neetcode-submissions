class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        # dp[i] = LIS at nums[i] 
        dp = [1] * (len(nums)+1) 

        for i in range(1,len(nums)): 
            for j in range(i): 
                if nums[j] < nums[i]:  
                    dp[i] = max(dp[i],1 + dp[j])
        
        return max(dp) 
