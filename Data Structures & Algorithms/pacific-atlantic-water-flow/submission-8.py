class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]: 
        rows = len(heights) 
        cols = len(heights[0]) 

        pac = set()
        atl = set()

        def dfs(r,c,prev,ocean): 
            if (
                r < 0 or 
                c < 0 or 
                r >= rows or 
                c >= cols or 
                heights[r][c] < prev or 
                (r,c) in ocean 
            ): return 

            ocean.add((r,c))
            dfs(r+1,c,heights[r][c],ocean)       
            dfs(r-1,c,heights[r][c],ocean) 
            dfs(r,c+1,heights[r][c],ocean) 
            dfs(r,c-1,heights[r][c],ocean)     

        for i in range(rows): 
            dfs(i,0,heights[i][0],pac)
            dfs(i,cols-1,heights[i][cols-1],atl)

        for i in range(cols): 
            dfs(0,i,heights[0][i],pac) 
            dfs(rows-1,i,heights[rows-1][i],atl) 
        
        output = []
        for i in range(rows): 
            for j in range(cols): 
                if (i,j) in pac and (i,j) in atl: output.append([i,j])
        
        return output 
