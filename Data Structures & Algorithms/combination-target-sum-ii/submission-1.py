class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort() 
        res = [] 
        path = [] 

        def backtrack(start,t): 
            if t == target: 
                res.append(path.copy()) 
                return 
            if t > target: 
                return 
            
            for i in range(start, len(candidates)): 
                if i > start and candidates[i] == candidates[i-1]: 
                    continue 
                
                path.append(candidates[i])  
                backtrack(i+1,candidates[i] + t) 
                path.pop()
        backtrack(0,0)  

        return res 