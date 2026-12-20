class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        maxArea = 0 
        rows = len(grid) 
        cols = len(grid[0]) 

        def dfs(r,c,area):  
            nonlocal maxArea
            if (
                r >= rows or
                c >= cols or
                r < 0 or
                c < 0 or 
                grid[r][c] == 0
            ): return 
            grid[r][c] = 0
            
            dfs(r+1,c,area+1) 
            dfs(r-1,c,area+1) 
            dfs(r,c+1,area+1) 
            dfs(r,c-1,area+1) 
            
            maxArea = max(maxArea,area) 

        for i in range(rows): 
            for j in range(cols): 
                if grid[i][j] == 1: 
                    dfs(i,j,1)  
                    
        return maxArea 