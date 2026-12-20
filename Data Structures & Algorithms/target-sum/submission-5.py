class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        dp = {}
        def backtrack(curr,idx):  
            if idx >= len(nums): 
                return 1 if curr == target else 0 
            if curr-nums[idx] in dp: 
                return dp[curr-nums[idx]]
            
            dp[curr-nums[idx]] = backtrack(curr-nums[idx],idx + 1)
            dp[curr+nums[idx]] = backtrack(curr-nums[idx],idx + 1)

            return dp[curr-nums[idx]] +  dp[curr+nums[idx]] 

        return backtrack(0,0)  

            