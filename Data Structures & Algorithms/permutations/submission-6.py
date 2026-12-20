class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        seen = set()

        def backtrack():
            if len(seen) == len(nums): 
                res.append(seen)  
                return 
            
            for n in nums: 
                if n not in seen: 
                    seen.add(n) 
                    backtrack() 
                    seen.remove(n) 
        backtrack()
        return res