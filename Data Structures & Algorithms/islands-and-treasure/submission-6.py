class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        rows = len(grid) 
        cols = len(grid[0]) 
        directions = [
            (1,0),
            (-1,0),
            (0,1),
            (0,-1)
        ]

        queue = deque() 
        for i in range(rows): 
            for j in range(cols): 
                if grid[i][j] == 0: 
                    queue.append((i,j)) 
        
        def bfs(): 
            while queue: 
                cr,cc = queue.popleft() 
                for dr,dc in directions: 
                    nr = cr + dr 
                    nc = cc + dc 
                    if (
                        nr >= rows or 
                        nc >= cols or 
                        nr < 0 or 
                        nc < 0 or 
                        grid[nr][nc] != 2147483647
                    ): continue 

                    grid[nr][nc] = grid[cr][cc] + 1 
                    queue.append((nr,nc)) 
        bfs() 
        
        

            