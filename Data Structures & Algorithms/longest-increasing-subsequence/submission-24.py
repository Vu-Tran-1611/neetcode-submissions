class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        # dp[idx] = longest increasing subsequence 
        #           ending at idx, including nums[idx] 

        dp = [1] * len(nums) 

        for i in range(1,len(nums)): 
            for j in range(i-1,-1,-1): 
                if nums[j] < nums[i]: 
                    dp[i] = max(dp[j] + 1,dp[i]) 
        

        return dp[len(nums)-1] 