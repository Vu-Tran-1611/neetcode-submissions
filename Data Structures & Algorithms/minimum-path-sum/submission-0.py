class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        rows = len(grid) 
        cols = len(grid[0]) 

        # dp[(i,j)] = Minimum path sum starting at ceil (i,j) 
        dp = {} 

        def dfs(i,j):  
            
            if (
                i == rows-1 and 
                j == cols-1 
            ): return grid[i][j] 
            
            if ( 
                i >= rows or 
                j >= cols 
            ): return float('inf')

            if (i,j) in dp: 
                return dp[(i,j)] 
            
            dp[(i,j)] = grid[i][j] + min(
                dfs(i+1,j), 
                dfs(i,j+1)
            )

            return dp[(i,j)]
        
        return dfs(0,0)  

        #  1 2 0  
        #  5 4 2  
        #  1 1 3  
    