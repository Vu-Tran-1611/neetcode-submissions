class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows,cols = len(grid),len(grid[0]) 

        directions = [
            (1,0),
            (-1,0),
            (0,1),
            (0,-1)
        ] 
        def bfs(r,c): 
            grid[r][c] = 0 
            queue = deque([(r,c)]) 
            area = 1

            while queue: 
                r,c = queue.popleft() 
                for dr,dc in directions: 
                    nr = r + dr 
                    nc = c + dc 
                    if (
                        nr >= rows or 
                        nc >= cols or 
                        nr < 0 or 
                        nc < 0 or 
                        grid[nr][nc] == 0
                    ) : continue  
                    grid[nr][nc] = 0 
                    queue.append((nr,nc)) 
                    area += 1 
            return area 
        maxArea = 0 
        for r in range(rows): 
            for c in range(cols): 
                if grid[r][c] == 1: 
                    maxArea = max(maxArea,bfs(r,c)) 
        
        return maxArea 
                