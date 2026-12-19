class Solution:
    def maxCoins(self, nums: List[int]) -> int:

        nums = [1] + nums + [1]
        # dp[(i,j)] = maximum of coins bursting ballons in range[i,j] 
        dp = {}

        def dfs(i,j): 
            if i > j: 
                return 0 
            
            if (i,j) in dp: 
                return dp[(i,j)] 
            
            maxCoin = 0  
            for k in range(i,j+1): 
                coin = nums[k] * nums[i-1] * nums[j+1] 
                coin += dfs(i,k-1) + dfs(k+1,j) 
                maxCoin = max(maxCoin,coin) 
            
            dp[(i,j)] = maxCoin

            return dp[(i,j)] 
        
        return dfs(1,len(nums)-2)