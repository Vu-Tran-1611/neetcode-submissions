import math 
class Solution:
    def maximalSquare(self, matrix: List[List[str]]) -> int:
        # dp[(i,j)] = maximum square area starting at i,j  
        dp = {} 
        
        rows = len(matrix) 
        cols = len(matrix[0]) 

        def dfs(i,j): 
            if ( 
                i >= rows or 
                j >= cols or  
                matrix[i][j] == '0' 
            ): 
                return 0  

            if (i,j) in dp: return dp[(i,j)]  

            # recurrence relation   
            length =  1 + int(math.sqrt(min(
                dfs(i+1,j),
                dfs(i,j+1), 
                dfs(i+1,j+1)
            )))
            dp[(i,j)] = length ** 2
            return dp[(i,j)]
        
        finalArea = 0 
        for i in range(rows): 
            for j in range(cols):  
                if matrix[i][j] == '1': 
                    finalArea = max(finalArea,dfs(i,j))
        
        return finalArea 
        
