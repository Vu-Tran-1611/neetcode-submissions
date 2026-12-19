class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        n = len(nums) 

        nums = [1] + nums + [1]
        # dp[(i,j)] = maximum coins when bursting ballons in range (i,j) 
        dp = {}

        def dfs(i,j):  
            if i > j: return 0 
            if (i,j) in dp: 
                return dp[(i,j)] 

            maxCoin = 0 
            for k in range(i,j+1):
                total = nums[i-1] * nums[k] * nums[j+1]  
                total += dfs(i,k-1) + dfs(k+1,j)   
                maxCoin = max(maxCoin,total)

            dp[(i,j)] = maxCoin
            return dp[(i,j)] 
        

        return dfs(1,len(nums)-2) 