class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows = len(grid) 
        cols = len(grid[0]) 
        queue = deque() 

        for i in range(rows): 
            for j in range(cols): 
                if grid[i][j] == 2: queue.append((i,j)) 
        time = 0
        flag = 0 
        while queue:   
            flag = 0 
            r,c = queue.popleft() 
            directions = [
                (1,0), 
                (-1,0), 
                (0,1), 
                (0,-1), 
            ] 
            for dr,dc in directions: 
                nr = r + dr
                nc = c + dc 
                if (
                    nr < 0 or
                    nc < 0 or
                    nr >= rows or
                    nc >= cols or 
                    grid[nr][nc] != 1
                ): continue 
                queue.append((nr,nc)) 
                grid[nr][nc] = 2 
                if flag == 0 : 
                    flag = 1 
                    time += 1 

        if flag == 0 and time == 0: return -1
        return time 