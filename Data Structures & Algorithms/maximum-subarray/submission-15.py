class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        # dp[(i,j)] = maximum subarray in nums starting from i ending at j  
        dp = {}
        for i in range(len(nums)): 
            dp[(i,i)] = nums[i] 

        def dfs(i,j): 
            if i == j: return nums[i] 
            if i > j: return 0 
            if (i,j) in dp: return dp[(i,j)] 
            dp[(i,j)] = max(
                            dfs(i+1,j) + nums[i],
                            dfs(i,j-1) + nums[j],
                            dfs(i+1,j-1) + nums[i] + nums[j]
                        ) 

            return dp[(i,j)] 
        
        dfs(0,len(nums)-1)   
        return max(dp.values()) if dp else nums[0]
