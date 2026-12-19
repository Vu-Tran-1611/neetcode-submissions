class Solution:
    def rob(self, nums: List[int]) -> int:
        #dp[i] = max profit up to house i 
        if len(nums) == 1: 
            return nums[0]
        def rob(house):  
            if len(house) == 1: 
                return house[0] 
            dp = [0] * len(house) 
            dp[0] = house[0]
            dp[1] = max(house[1],house[0]) 

            for i in range(2,len(house)): 
                dp[i] = max(house[i] + dp[i-2], dp[i-1] ) 
            
            return dp[-1] 
        
        return max(rob(nums[:-1]),rob(nums[1:])) 

