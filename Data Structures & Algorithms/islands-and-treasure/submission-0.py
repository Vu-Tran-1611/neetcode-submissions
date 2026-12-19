class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        rows = len(grid) 
        cols = len(grid[0]) 
        queue = deque() 

        for i in range(rows): 
            for j in range(cols): 
                if grid[i][j] == 0: 
                    queue.append( (i,j) ) 
        
        while queue: 
            r,c = queue.popleft() 
            direction = [
                (1,0),
                (-1,0), 
                (0,1),
                (0,-1)
            ]
            for dr,dc in direction: 
                nr = r + dr 
                nc = c + dc 
                if (
                    nr < 0 or 
                    nc < 0 or 
                    nr >= rows or
                    nc >= cols or 
                    grid[nr][nc] != 2147483647
                ): continue 
                queue.append( (nr,nc) )
                grid[nr][nc] = grid[r][c] + 1  
                
        return 