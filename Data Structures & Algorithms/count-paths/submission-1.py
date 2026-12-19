class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        rows = [1] * n 

        for r in range(m-2,-1,-1): 
            newRows = [1] * n  
            for c in range(n-2,-1,-1):  
                newRows[c] = newRows[c+1] +  rows[c] 
            
            rows = newRows 
        
        return rows[0]
        
