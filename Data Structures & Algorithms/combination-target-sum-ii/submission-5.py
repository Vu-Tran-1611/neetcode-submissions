class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort() 
        path = [] 
        res = [] 

        def backtrack(start,s):  
            if s > target: 
                return 
            if s == target: 
                res.append(path.copy())
                return 
            
            for i in range(start, len(candidates)): 
                if not (i > start and candidates[i] == candidates[i-1] ): 
                    path.append(candidates[i]) 
                    backtrack(i+1,s+candidates[i])
                    path.pop()
        
        backtrack(0,0) 
        
        return res 