class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1: 
            return nums[0] 
        
        def getMaxRob(h): 
            if len(h) == 1: 
                return h[0] 

            #dp[i] = max accumulated profit at house i  
            dp = [0] * len(h) 
            dp[0] = h[0] 
            dp[1] = max(h[0],h[1]) 

            for i in range(2,len(h)): 
                dp[i] = max(dp[i-1],dp[i-2] + h[i]) 
            
            return dp[len(h)-1] 
        
        return max(getMaxRob(nums[1:]),getMaxRob(nums[:-1]))
        
