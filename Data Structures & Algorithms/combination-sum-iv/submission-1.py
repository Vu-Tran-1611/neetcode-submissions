class Solution:
    def combinationSum4(self, nums: List[int], target: int) -> int:
        # dp[(a)]:     number of distinct sequences of denominations 
        #              that add up to a assuming 0-indexed array 

        dp = {}
        def dfs(a): 
            if a == 0: return 1 
            if a in dp:
                return dp[a]
            res = 0 
            for idx in range(len(nums)): 
                if a - nums[idx] >= 0: 
                    res += dfs(a-nums[idx])    
            dp[a] = res 
            return dp[a] 

        return dfs(target)
