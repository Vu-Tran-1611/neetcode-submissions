class Solution: 
    def partition(self, s: str) -> List[List[str]]:
        res = [] 
        path = [] 
        def isPalin(x): 
            return x == x[::-1]  
        

        def backtrack(start): 
            if start == len(s): 
                res.append(path.copy()) 
                return 
            
            for i in range(start,len(s)): 
                x = s[start:i+1] 
                if isPalin(x): 
                    path.append(x) 
                    backtrack(i+1)
                    path.pop()  
                    
        backtrack(0)  
        
        return res 