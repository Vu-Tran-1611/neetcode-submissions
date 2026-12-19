class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        
        output = [] 
        used = []
        def dfs(idx,total): 
            if total == target: 
                output.append(used.copy()) 
                return 
            if total > target or idx >= len(nums): 
                return  
            
            used.append(nums[idx]) 
            dfs(idx,total + nums[idx])  
            used.pop()  
            dfs(idx+1,total)  

            return 

        dfs(0,0) 

        return output 
