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
            while queue: 
                r,c = queue.popleft() 
                grid[r][c] = '0'
                for dr,dc in directions: 
                    nr,nc = r + dr, c+dc 
                    if (
                        nr < 0 or 
                        nc < 0 or 
                        nr >= rows or 
                        nc >= cols or 
                        grid[nr][nc] == '0'
                    ): continue 
                    queue.append((nr,nc))

        islands = 0 
        for r in range(rows): 
            for c in range(cols): 
                if grid[r][c] == '1': 
                    islands += 1 
                    bfs(r,c)
                    grid[r][c] = '0' 

        return islands