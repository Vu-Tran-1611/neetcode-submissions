class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows = len(grid) 
        cols = len(grid[0]) 
        count = 0 
        def bfs(r,c): 
            queue = deque([ (r,c) ]) 
            grid[r][c] = '0'
            
            directions = [
                (1,0), 
                (-1,0), 
                (0,1),
                (0,-1)
            ] 
            while queue: 
                visit = queue.popleft() 
                
                for d in directions: 
                    nr,nc = visit[0] + d[0] , visit[1] + d[1] 
                    if (nr < 0
                        or nc < 0 
                        or nr >= rows
                        or nc >= cols 
                        or grid[nr][nc] == '0'
                    ): continue  
                    grid[nr][nc] = '0'
                    queue.append((nr,nc)) 

        for i in range(rows):
            for j in range(cols): 
                if grid[i][j] == '1': 
                    count += 1 
                    bfs(i,j) 
        
        return count