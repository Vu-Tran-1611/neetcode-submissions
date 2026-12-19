class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = [] 
        path = []
        
        def checkPalin(t): 
            return t == t[::-1] 
        
        def backtrack(start): 
            if start >= len(s): 
                res.append(path.copy()) 
                return 

            for i in range(start,len(s)): 
                t = s[start:i+1] 
                if checkPalin(t): 
                    path.append(t)  
                    backtrack(i+1)
                    path.pop() 
        
        backtrack(0) 

        print(res)
        return res 

