class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows = len(grid) 
        cols = len(grid[0]) 
        maxArea = 0 

        def bfs(r,c): 
            queue = deque([ (r,c) ]) 
            grid[r][c] = 0 
            area = 1

            directions = [
                (1,0),
                (-1,0),
                (0,1),
                (0,-1)
            ]

            while queue: 
                vr, vc = queue.popleft() 
                for dr,dc in directions: 
                    nr = vr + dr
                    nc = vc + dc 
                    if (
                        nr < 0 or
                        nc < 0 or 
                        nr >= rows or 
                        nc >= cols  or
                        grid[nr][nc] == 0 
                    ): continue 

                    grid[nr][nc] = 0 
                    area += 1 
                    queue.append((nr,nc)) 
            return area

        for i in range(rows): 
            for j in range(cols): 
                if grid[i][j] == 1: 
                    maxArea = max(maxArea,bfs(i,j)) 
        
        return maxArea 