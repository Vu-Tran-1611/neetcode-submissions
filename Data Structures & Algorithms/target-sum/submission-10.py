class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        #dp[i] = number of ways to add up to i 
        dp = defaultdict(int)
        dp[0] = 1 

        for n in nums: 
            copy_dp = defaultdict(int)
            for k,t in dp.items(): 
                copy_dp[k+n] += t
                copy_dp[k-n] += t
            dp = copy_dp 
        return dp[target] 



