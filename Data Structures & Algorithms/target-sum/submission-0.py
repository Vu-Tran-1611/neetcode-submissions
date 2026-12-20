class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        #dp[i] = number of ways to add up to i 
        dp = defaultdict(int)
        dp[0] = 1 

        for n in nums: 
            copy_dp = dp.copy()
            for k,t in list(dp.items()): 
                copy_dp[n+t] += dp[t] 
                copy_dp[n-t] += dp[t] 
            dp = copy_dp 
        return dp[target] 



