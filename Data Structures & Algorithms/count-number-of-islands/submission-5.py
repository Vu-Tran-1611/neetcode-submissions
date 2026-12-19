class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows = len(grid) 
        cols = len(grid[0]) 
        cnt = 0  

        directions = [
            (1,0),
            (-1,0),
            (0,1),
            (0,-1)
        ]

        def bfs(r,c): 
            queue = deque([(r,c)]) 

            while queue: 
                r,c = queue.popleft() 
                for dr, dc in directions: 
                    nr = r + dr 
                    nc = c + dc 
                    if (
                        nr < 0 or 
                        nc < 0 or 
                        nr >= rows or 
                        nc >= cols or 
                        grid[nr][nc] == '0' 
                    ): continue
                    queue.append((nr,nc))
                    grid[nr][nc] = '0' 
                    

        for i in range(rows): 
            for j in range(cols): 
                if grid[i][j] == '1': 
                    cnt += 1 
                    bfs(i,j)
        
        return cnt 