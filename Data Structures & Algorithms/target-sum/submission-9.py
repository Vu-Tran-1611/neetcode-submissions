class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        mp = defaultdict(int)
        def dfs(idx,total): 
            
            if (idx,total) in mp: 
                return mp[(idx,total)]

            if idx >= len(nums): 
                if total == target: 
                    return 1 
                return 0 

            mp[(idx,total)] += dfs(idx+1,total + nums[idx]) 
            mp[(idx,total)] += dfs(idx+1,total - nums[idx]) 

            return mp[(idx,total)] 
        
        dfs(0,0) 
        return mp[(len(nums),target)] 