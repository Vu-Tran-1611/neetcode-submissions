class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        #dp[(idx,t)]: Number of different ways that using nums at idx backward
        #             total to t 

        dp = {} 

        def dfs(idx,t): 
            if idx < 0: 
                if t != target: return 0 
                return 1 
            
            if (idx,t) in dp: return dp[(idx,t)] 

            dp[(idx,t)] = dfs(idx-1,t+nums[idx]) + dfs(idx-1,t-nums[idx]) 
            
            return dp[(idx,t)]

        return dfs(len(nums)-1,0) 
