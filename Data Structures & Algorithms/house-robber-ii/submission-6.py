class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) <= 1: return nums[0] 

        def maxRob(house): 
            if len(house) <= 1: return house[0] 

            # dp[i] = max robbed money from house 0 to house i 
            dp = [0] * len(house)
            dp[0] = house[0] 
            dp[1] = max(house[0],house[1])
            for i in range(1,len(house)): 
                dp[i] = max(dp[i-1],dp[i-2] + house[i]) 
            
            return dp[-1] 
        
        return max( maxRob(nums[1:]), maxRob(nums[:-1]) )