class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        # dp[idx] = LIS of nums[idx] 
        dp = [-1] * len(nums)

        def dfs(idx): 
            if dp[idx] != -1: 
                return dp[idx]
            LIS = 1
            for j in range(idx): 
                if nums[j] < nums[idx]: 
                    LIS = max(LIS,dfs(j) + 1) 

            dp[idx] = LIS
            return dp[idx] 
        
        return max(dfs(idx) for idx in range(len(nums)))  