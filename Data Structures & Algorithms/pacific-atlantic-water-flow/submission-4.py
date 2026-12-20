class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]: 
        rows,cols = len(heights),len(heights[0])
        pars = []
        atl = [] 

        def dfs(r,c,prev,island): 
            if (
                r < 0 or 
                c < 0 or 
                r >= rows or 
                c >= cols or 
                (r,c) in island or 
                prev > grid[r][c] 
            ): return 

            island.append((r,c)) 
            dfs(r+1,c,grid[r][c],island)
            dfs(r+1,c,grid[r][c],island)
            dfs(r+1,c,grid[r][c],island)