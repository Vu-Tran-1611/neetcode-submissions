class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows = len(grid) 
        cols = len(grid[0]) 
        maxArea = 0 
        directions = [
            (1,0), 
            (-1,0),
            (0,1), 
            (0,-1)
        ]
        def bfs(r,c): 
            queue = deque([(r,c)])
            grid[r][c] = 0
            area = 1
            while queue: 
                r,c = queue.popleft() 
                for dr,dc in directions: 
                    nr = r + dr 
                    nc = c + dc  
                    # Hit the bounds or hit the visited cell
                    if (
                        nr < 0 or 
                        nc < 0 or 
                        nr >= rows or 
                        nc >= cols or 
                        grid[nr][nc] == 0
                    ): continue  
                    # Found new island 
                    area += 1 
                    grid[nr][nc] = 0  
                    queue.append((nr,nc))
            return area 


        for i in range(rows): 
            for j in range(cols): 
                if grid[i][j] == 1: 
                    maxArea = max(bfs(i,j),maxArea)

        return maxArea