class Solution:
    def rob(self, nums: List[int]) -> int:
        
        def maxRob(house): 
            if len(house) == 1: return house[0] 
            dp = [0] * len(house) 
            dp[0] = house[0] 
            dp[1] = max(house[0],house[1]) 

            for i in range(2,len(house)): 
                dp[i] = max(dp[i-2] + house[i],dp[i-1]) 

            return dp[-1]
        
        if len(nums) == 1: return nums[0] 
        if len(nums) == 2: return max(nums[0],nums[1]) 

        return max( maxRob(nums[:-1]),maxRob(nums[1:]) )
