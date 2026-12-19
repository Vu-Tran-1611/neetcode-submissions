class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        nums = [1] + nums + [1] 
        
        #dp[i][j] = maximum coins bursting balloons in range (i,j) 
        dp = [[0] * len(nums) for _ in range(len(nums))] 

        for i in range(len(nums)-2,0,-1): 
            for j in range(i,len(nums)-1): 
                for k in range(i,j+1): 
                    coins = nums[i-1] * nums[k] * nums[j+1] 
                    coins += dp[i][k-1] + dp[k+1][j] 
                    dp[i][j] = max(dp[i][j],coins)

        return dp[1][-2] 

        #        0  1  2  3  4  5 
        #        1  4  2  3  7  1
        # 0 1    1           
        # 1 4    0. 
        # 2 2    0  0
        # 3 3    0  0  0 
        # 4 7    0  0  0  0     
        # 5 1    0  0  0  0  0  1 
