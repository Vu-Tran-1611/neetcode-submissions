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
            grid[r][c] = '0' 

            while queue: 
                cr,cc = queue.popleft() 
                for dr,dc in directions: 
                    nr = dr + cr 
                    nc = dc + cc 
                    if (
                        nr >= rows or 
                        nc >= cols or 
                        nr < 0 or 
                        nc < 0 or 
                        grid[nr][nc] == '0'
                    ): continue 

                    grid[nr][nc] = '0' 
                    queue.append((nr,nc))  
        
        cnt = 0 
        for i in range(rows):
            for j in range(cols): 
                if grid[i][j] == '1': 
                    cnt += 1 
                    bfs(i,j)
 

        return cnt 


