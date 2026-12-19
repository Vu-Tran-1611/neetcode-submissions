class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        rows = len(matrix) 
        cols = len(matrix[0]) 

        # dp[(i,j)] = Length of the longest increasing matrix starting at ceil i,j 
        dp = {}
        def dfs(i,j,prev): 
            if (
                i < 0 or 
                j < 0 or 
                i >= rows or 
                j >= cols or  
                matrix[i][j] <= prev
            ): return 0  

            if (i,j) in dp: return dp[(i,j)] 
            
            dp[(i,j)] = 1 + max(
                dfs(i+1,j,matrix[i][j]), 
                dfs(i-1,j,matrix[i][j]), 
                dfs(i,j-1,matrix[i][j]), 
                dfs(i,j+1,matrix[i][j])
            )

            return dp[(i,j)]
        
        bestPath = 0 
        for i in range(rows): 
            for j in range(cols): 
                bestPath = max( bestPath,dfs(i,j,float("-inf")) )   
        
        return bestPath 
