class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows = len(grid) 
        cols = len(grid[0])  

        directions = [
            (1,0), 
            (-1,0),
            (0,1),
            (0,-1 )
        ]

        def bfs(r,c):   

            queue = deque([(r,c)]) 
            grid[r][c] = 0 
            area = 1

            while queue: 
                cr,cc = queue.popleft() 
                for dr,dc in directions: 
                    nr = dr + cr 
                    nc = dc + cc 
                    if ( 
                        nr >= rows or 
                        nc >= cols or 
                        nr < 0 or 
                        nc < 0 or 
                        grid[nr][nc] == 0 
                    ): continue 
                    area += 1 
                    grid[nr][nc] = 0 
                    queue.append((nr,nc))  
            return area 
        
        area = 0
        for i in range(rows): 
            for j in range(cols):  
                if grid[i][j] == 1: 
                    area = max(area,bfs(i,j)) 
        
        return area 
