class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        path = []
        seen = set()

        def backtrack():
            if len(path) == len(nums): 
                res.append(path.copy())  
                return 
            
            for n in nums: 
                if n not in seen: 

                    seen.add(n) 
                    path.append(n)
                    
                    backtrack() 
                    
                    path.pop()
                    seen.remove(n) 
                    
        backtrack()
        return res