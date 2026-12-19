class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows = len(grid) 
        cols = len(grid[0]) 
        directions = [ 
            (1,0), 
            (-1,0), 
            (0,1),
            (0,-1)
        ]
        def bfs(r,c):  
            queue = deque([(r,c)]) 
            grid[r][c] = '0' 
            while queue: 
                cr,cc = queue.popleft() 
                for dr,dc in directions: 
                    nr = cr + dr 
                    nc = cc + dc 
                    if (
                        nr < 0 or 
                        nc < 0 or 
                        nr >= rows or 
                        nc >= cols or 
                        grid[nr][nc] == '0'
                    ): continue 
                    grid[nr][nc] = '0' 
                    queue.append((nr,nc))
        
        cnt = 0 
        for r in range(rows): 
            for c in range(cols): 
                if grid[r][c] == '1':  
                    bfs(r,c)  
                    cnt += 1 
        
        return cnt 
