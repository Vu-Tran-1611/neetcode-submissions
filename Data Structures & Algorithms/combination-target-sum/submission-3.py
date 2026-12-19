class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = [] 
        path = []
        
        def backtrack(start,s): 
            if s > target: 
                return 
            if s == target: 
                res.append(path.copy()) 
                return 
            
            for i in range(start,len(nums)): 
                path.append(nums[i]) 
                backtrack(i,s + nums[i]) 
                path.pop() 

        backtrack(0,0)  

        return res 