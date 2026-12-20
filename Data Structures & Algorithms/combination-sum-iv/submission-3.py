class Solution:
    def combinationSum4(self, nums: List[int], target: int) -> int:
        # dp[t]: Number of distinct sequence of nums 
        #        that add up to t 

        dp = defaultdict(int)
        dp[0] = 1  

        for i in range(len(nums)):  
            for a in range(target+1): 
                if a - nums[i] >= 0: 
                    dp[a] += dp[a-nums[i]]  
        
        return dp[target]