class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        # dp[a]: Number of different ways that we can build the expression  
        #        using some subsets in nums total add up to a 

        dp = defaultdict(int) 
        dp[0] = 1 

        for n in nums:  
            copy_dp = defaultdict(int)
            for k,v in dp.items(): 
                copy_dp[k + n] += v 
                copy_dp[k - n] += v 
            dp = copy_dp 
        
        return dp[target]