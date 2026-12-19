class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = [] 
        path = [] 
        used = set() 

        def backtrack(): 
            if len(path) == len(nums): 
                res.append(path.copy()) 
            
            for i in range(len(nums)): 
                if nums[i] not in used: 
                    path.append(nums[i]) 
                    used.add(nums[i]) 
                    backtrack() 
                    path.pop() 
                    used.remove(nums[i]) 
        
        backtrack() 
        return res 