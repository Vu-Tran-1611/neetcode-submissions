class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows = len(grid) 
        cols = len(grid[0]) 
        directions = [
            (1,0),
            (-1,0),
            (0,1),
            (0,-1)
        ] 

        queue = deque() 
        fresh = 0 

        for i in range(rows): 
            for j in range(cols): 
                if grid[i][j] == 2: 
                    queue.append((i,j,0))  
                if grid[i][j] == 1: 
                    fresh += 1 
        
        time = 0
        while queue:  
            cr,cc,t = queue.popleft() 
            time = max(time,t)
            for dr,dc in directions: 
                nr = cr + dr 
                nc = cc + dc 
                if (
                    nr >= rows or 
                    nc >= cols or 
                    nr < 0 or 
                    nc < 0 or 
                    grid[nr][nc] != 1
                ): continue 
                grid[nr][nc] = 2 
                fresh -= 1 
                queue.append((nr,nc,t+1))
                
        return time if fresh == 0 else -1 
