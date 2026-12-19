class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        # dp[ (idx,total) ] = number of ways to add up total at idx 
        dp = {}
        def dfs(idx,total): 
            if (idx,total) in dp: 
                return dp[(idx,total)] 
            if idx >= len(nums):  
                if total == target: 
                    return 1
                return 0
            
            dp[(idx,total)] = dfs(idx+1,-nums[idx] + total) + dfs(idx+1,nums[idx] + total) 

            return dp[(idx,total)] 
        
        return dfs(0,0) 
        