class Solution:
    def combinationSum4(self, nums: List[int], target: int) -> int:
        # dp[t]: Number of distinct combination of nums 
        #        that add up to t 

        dp = defaultdict(int)
        dp[0] = 1  

        for a in range(target+1): 
            for i in range(len(nums)):  
                if a - nums[i] >= 0: 
                    dp[a] += dp[a-nums[i]]  
        
        return dp[target]