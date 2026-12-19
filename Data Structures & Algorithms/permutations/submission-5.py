class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        seen = set() 
        res = []
        path = [] 

        def backtrack(): 
            if len(path) == len(nums): 
                res.append(path.copy()) 
                return 
            
            for n in nums: 
                if n not in seen: 
                    path.append(n) 
                    seen.add(n) 
                    backtrack() 
                    path.pop()
                    seen.remove(n) 
        backtrack()
        return res 