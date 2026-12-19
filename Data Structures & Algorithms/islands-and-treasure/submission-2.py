class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        treasures = deque()
        rows = len(grid) 
        cols = len(grid[0]) 
        
        for r in range(rows): 
            for c in range(cols): 
                if grid[r][c] == 0: 
                    treasures.append((r,c)) 
        
        directions = [
            (1,0), 
            (-1,0),
            (0,1),
            (0,-1)
        ]
        while treasures:  
            r,c = treasures.popleft()
            for dr,dc in directions: 
                nr,nc = r+dr,c+dc 
                if (
                    nr < 0 or 
                    nc < 0 or 
                    nr >= rows or
                    nc >= cols or 
                    grid[nr][nc] != 2147483647
                ): continue  
                treasures.append((nr,nc))
                grid[nr][nc] = grid[r][c] + 1 
       
        
