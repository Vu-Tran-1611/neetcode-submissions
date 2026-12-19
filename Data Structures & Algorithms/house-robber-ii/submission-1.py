class Solution:
    def rob(self, nums: List[int]) -> int: 
        
        if len(nums) == 1: return nums[0]  

        def rob_help(numList): 
            if len(numList) == 0: return 0 
            if len(numList) == 1: return numList[0] 
            dp = [0] * len(numList) 
            dp[0] = numList[0] 
            dp[1] = max(numList[0],numList[1]) 

            for i in range(2,len(numList)): 
                dp[i] = max(dp[i-1],dp[i-2] + numList[i]) 

            return dp[-1]
            
        rob1 = rob_help(nums[:-1]) 
        rob2 = rob_help(nums[1:]) 
        
        return max(rob1,rob2) 
    
   