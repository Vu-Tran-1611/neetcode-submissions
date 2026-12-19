class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows,cols = len(grid),len(grid[0]) 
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
                for dr,dc in directions:  
                    nr,nc = r + dr,c + dc 
                    if (
                        nr >= rows or 
                        nc >= cols or 
                        nr < 0 or 
                        nc < 0 or 
                        grid[nr][nc] == '0'
                    ): continue 
                    grid[nr][nc] = '0' 
                    queue.append((nr,nc))
            return 
        
        cnt = 0 
        
        for r in range(rows):
            for c in range(cols): 
                if grid[r][c] == '1': 
                    bfs(r,c) 
                    cnt += 1
        return cnt 