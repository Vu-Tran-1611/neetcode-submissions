class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]: 
        rows,cols = len(heights),len(heights[0])
        pac = []
        atl = [] 

        def dfs(r,c,prev,island): 
            if (
                r < 0 or 
                c < 0 or 
                r >= rows or 
                c >= cols or 
                (r,c) in island or 
                prev > heights[r][c] 
            ): return 

            island.append((r,c)) 
            dfs(r+1,c,heights[r][c],island)
            dfs(r-1,c,heights[r][c],island)
            dfs(r,c+1,heights[r][c],island)
            dfs(r,c-1,heights[r][c],island) 
        
        for r in range(rows): 
            dfs(r,0,heights[r][0],pac) 
            dfs(r,cols-1,heights[r][cols-1],atl) 
        
        for c in range(cols): 
            dfs(0,c,heights[0][c],pac) 
            dfs(rows-1,c,heights[rows-1][c],atl) 
        
        output = []
        for r in range(rows):
            for c in range(cols): 
                if (r,c) in pac and (r,c) in atl: 
                    output.append([r,c]) 

        return output