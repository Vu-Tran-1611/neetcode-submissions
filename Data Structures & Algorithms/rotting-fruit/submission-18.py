class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows = len(grid) 
        cols = len(grid[0])
        queue = deque() 
        fresh = 0  

        for r in range(rows): 
            for c in range(cols): 
                if grid[r][c] == 2: 
                    queue.append((r,c,0)) 
                if grid[r][c] == 1: 
                    fresh += 1   

        directions = [
            (1,0),
            (-1,0),
            (0,1),
            (0,-1)
        ]

        maxTime = 0 
        while queue:  
            cr,cc,t = queue.popleft()
            maxTime = max(maxTime,t)
            for dr,dc in directions: 
                nr = cr + dr 
                nc = cc + dc 
                if (
                    nr < 0 or 
                    nc < 0 or 
                    nr >= rows or 
                    nc >= cols or 
                    grid[nr][nc] != 1
                ): continue 
                grid[nr][nc] = 2 
                fresh -= 1 
                queue.append((nr,nc,t+1))
        
        return maxTime if fresh == 0 else -1 