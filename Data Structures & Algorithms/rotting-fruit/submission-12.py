class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        queue = deque() 
        rows = len(grid) 
        cols = len(grid[0])
        fresh = 0
        for r in range(rows): 
            for c in range(cols): 
                if grid[r][c] == 2: 
                    queue.append((r,c,0)) 
                if grid[r][c] == 1: 
                    fresh += 1 
        maxTime = 0
        direc = [
            (1,0),
            (-1,0),
            (0,1),
            (0,-1)
        ] 
        while queue: 
            r,c,time = queue.popleft()  
            maxTime = max(maxTime,time)
        
            for dr,dc in direc: 
                nr,nc = r + dr, c+ dc 
                if (
                    nr < 0 or 
                    nc < 0 or 
                    nr >= rows or 
                    nc >= cols or 
                    grid[nr][nc] != 1
                ):continue  
                
                queue.append((nr,nc,time+1)) 
                grid[nr][nc] = 2 
                fresh -= 1
        if fresh > 0: return -1 
        return maxTime 

