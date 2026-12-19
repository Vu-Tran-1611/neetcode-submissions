class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        rows = len(heights) 
        cols = len(heights[0]) 
        pac = set() 
        atl = set()
        stack = []
       

        # Check pacific reachable start from cells in pacific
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
        for j in range(cols):   
            dfs(0,j,heights[0][j],pac)
            dfs(rows-1,j,heights[rows-1][j],atl)
    
        for i in range(rows):  
            dfs(i,0,heights[i][0],pac)
            dfs(i,cols-1,heights[i][cols-1],atl) 

        res = [] 

        for r in range(rows): 
            for c in range(cols): 
                if (r,c) in pac and (r,c) in atl: res.append([r,c]) 
        
        return res 
