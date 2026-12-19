class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        path = []
        def dfs(idx): 
            if idx >= len(nums): 
                res.append(path.copy())
                return 
            path.append(nums[idx]) 
            dfs(idx+1) 
            path.pop() 
            dfs(idx+1) 
        dfs(0) 
        return res 

            