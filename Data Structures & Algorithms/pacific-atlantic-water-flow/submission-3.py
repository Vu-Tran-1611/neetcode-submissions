class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        rows = len(heights) 
        cols = len(heights[0]) 

        pacs = set()
        atls = set()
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

        for c in range(cols): 
            dfs(0,c,heights[0][c],pacs) 
            dfs(rows-1,c,heights[rows-1][c],atls) 
        
        for r in range(rows): 
            dfs(r,0,heights[r][0],pacs) 
            dfs(r,cols-1,heights[r][cols-1],atls) 
        
        out = [ ]
        for r in range(rows): 
            for c in range(cols): 
                if (r,c) in pacs and (r,c) in atls: out.append([r,c]) 
        
        return out 
            