class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows = len(grid) 
        cols = len(grid[0]) 
        queue = deque() 
        fresh = 0 
        for i in range(rows): 
            for j in range(cols):  
                if grid[i][j] == 2: queue.append((i,j,0))   
                elif grid[i][j] == 1: fresh += 1 
        directions = [
            (1,0), 
            (-1,0), 
            (0,1), 
            (0,-1), 
        ] 
        maxTime = 0
        while queue:    
     
            r,c,time = queue.popleft()  
            maxTime = max(time,maxTime) 

            
            for dr,dc in directions: 
                nr = r + dr
                nc = c + dc  
                # Out of bound or hit the rotten or hit the empty 
                if (
                    nr < 0 or
                    nc < 0 or
                    nr >= rows or
                    nc >= cols or 
                    grid[nr][nc] != 1
                ): continue  
                # hit the fresh 
                queue.append((nr,nc,time+1)) 
                grid[nr][nc] = 2  
                fresh -= 1 
        if fresh > 0: return -1 
        return maxTime 