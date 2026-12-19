class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        path = []
        res= [] 
        seen = set()

        def backtrack(): 
            if len(seen) == len(nums): 
                res.append(path.copy()) 
                return 
            for i in range(len(nums)): 
                if nums[i] not in seen: 
                    path.append(nums[i]) 
                    seen.add(nums[i]) 
                    backtrack()
                    seen.remove(nums[i])
                    path.pop()  
        backtrack()
        return res
                

        