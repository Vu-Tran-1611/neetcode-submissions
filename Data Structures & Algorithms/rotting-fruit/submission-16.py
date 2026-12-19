class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows,cols = len(grid),len(grid[0])
        queue = deque() # triplet: r,c,time 
        fresh = 0  
        for r in range(rows): 
            for c in range(cols): 
                if grid[r][c] == 1: fresh += 1 
                elif grid[r][c] == 2: 
                    queue.append((r,c,0))
        directions = [
            (1,0),
            (-1,0),
            (0,1), 
            (0,-1)
        ] 
        maxTime = 0
        while queue: 
            r,c,time = queue.popleft() 
            maxTime = max(time,maxTime)
            for dr,dc in directions: 
                nr = dr + r 
                nc = dc + c 
                if ( 
                    nr >= rows or 
                    nc >= cols or 
                    nr < 0 or 
                    nc < 0 or 
                    grid[nr][nc] != 1
                ): continue 
                grid[nr][nc] = 2 
                fresh -= 1 
                queue.append((nr,nc,time+1))

        if fresh != 0: 
            return -1 
        
        return maxTime 