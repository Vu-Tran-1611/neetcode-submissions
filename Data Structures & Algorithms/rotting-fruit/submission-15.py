class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows,cols = len(grid),len(grid[0]) 
        queue = deque() 
        fresh = 0
        time = 0
        for r in range(rows):
            for c in range(cols): 
                if grid[r][c] == 2: 
                    queue.append((r,c,time)) 
                elif grid[r][c] == 1: 
                    fresh += 1 
        direction = [
            (1,0),
            (-1,0),
            (0,1),
            (0,-1)
        ]
        maxTime = 0
        while queue:
            r,c,time = queue.popleft() 
            maxTime = max(time,maxTime)
            for dr,dc in direction: 
                nr,nc = r + dr, c + dc
                if (
                    nr < 0 or 
                    nc < 0 or 
                    nr >= rows or 
                    nc >= cols or 
                    grid[nr][nc] != 1
                ): continue 
                fresh -= 1 
                grid[nr][nc] = 2 
                queue.append((nr,nc,time+1)) 

        if fresh > 0: return -1
        else: return time 
