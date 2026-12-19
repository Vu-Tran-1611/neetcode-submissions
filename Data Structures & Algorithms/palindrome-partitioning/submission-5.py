class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = []
        path = [] 

        def isPalin(st): 
            return st == st[::-1] 
        
        def backtrack(start): 
            if start == len(s): 
                res.append(path.copy())
                return  
            
            for i in range(start,len(s)): 
                st = s[start:i+1] 
                if isPalin(st): 
                    path.append(st) 
                    backtrack(i+1) 
                    path.pop() 
        
        backtrack(0) 
        return res 
            