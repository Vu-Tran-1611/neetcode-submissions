class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        
        rows = len(grid) 
        cols = len(grid[0]) 
        
        def dfs(r,c): 
            if (
                r >= rows or 
                c >= cols or 
                r < 0 or 
                c < 0 or 
                grid[r][c] == 0
            ): return 0
            grid[r][c] = 0
            area = 1 
            area += dfs(r+1,c)
            area += dfs(r-1,c) 
            area += dfs(r,c+1) 
            area += dfs(r,c-1)
            
            return area  

        area = 0 
        for i in range(rows): 
            for j in range(cols): 
                if grid[i][j] == 1: 
                    area = max(dfs(i,j),area) 

        return area 