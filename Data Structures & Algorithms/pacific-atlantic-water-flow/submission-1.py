class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        rows = len(heights) 
        cols = len(heights[0])  
        pac = set()
        atl = set()
        def dfs(r,c,prevHeight,ocean): 
            if (
                r < 0 or 
                c < 0 or 
                r >= rows or 
                c >= cols or 
                (r,c) in ocean or 
                heights[r][c] < prevHeight 
            ): return 
            
            ocean.add((r,c)) 
            dfs(r+1,c,heights[r][c],ocean) 
            dfs(r-1,c,heights[r][c],ocean)
            dfs(r,c+1,heights[r][c],ocean) 
            dfs(r,c-1,heights[r][c],ocean) 

        for col in range(cols): 
            dfs(0,col,heights[0][col],pac) 
            dfs(rows-1,col,heights[rows-1][col],atl)  
        for row in range(rows): 
            dfs(row,0,heights[row][0],pac) 
            dfs(row,cols-1,heights[row][cols-1],atl) 
        out = []
        for r in range(rows): 
            for c in range(cols): 
                if (r,c) in pac and (r,c) in atl: 
                    out.append((r,c)) 
        
        return out 