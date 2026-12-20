class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        n = len(nums) 

        # dp[i] = largest product at nums[i] 
        dp = [0] * (n+1) 
        dp[0] = nums[0]
        for i in range(1,n): 
            dp[i] = max(dp[i-1] * nums[i], nums[i]) 
        

        # 2 -2 3 
        # 0 1 2 
        # dp[0] = 2 
        return max(dp)
        
        


