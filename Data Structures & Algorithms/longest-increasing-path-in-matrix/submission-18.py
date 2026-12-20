class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:    

        rows = len(matrix)
        cols = len(matrix[0])

        # dp[(i,j)] = Longest Increasing Path ending at i,j 
        dp = {} 
        m = {}
        for i in range(rows): 
            for j in range(cols): 
                dp[(i,j)] = 1  
                m[(i,j)] = matrix[i][j]
        
        for i in range(-1,rows + 1): 
            m[(i,-1)] = float("-inf")
            m[(i,cols)] = float("-inf") 
            dp[(i,-1)] = float("-inf")
            dp[(i,cols)] = float("-inf") 
            
                    
        for i in range(-1,cols + 1): 
            m[(-1,i)] = float("-inf")
            m[(rows,i)] = float("-inf") 
            dp[(-1,i)] = float("-inf")
            dp[(rows,i)] = float("-inf") 
        
        directions = [
            (1,0),
            (-1,0),
            (0,1),
            (0,-1)
        ]
        
        def bfs(i,j): 
            queue = deque([ (i,j) ]) 
            visited = set([ (i,j) ]) 
       
            while queue: 
                i,j = queue.popleft()   
                if (i,j) in checked: 
                    return None
                for dr,dc in directions: 
                    nr,nc = i + dr, j + dc 
                    if (
                        nr < -1 or 
                        nc < -1 or 
                        nr > rows or 
                        nc > cols 

                    ): continue 
                    
                    if m[(i,j)] > m[(nr,nc)]: 
                        dp[(i,j)] = max(dp[(i,j)],dp[(nr,nc)] + 1)   

                    if m[(i,j)] <= m[(nr,nc)] and (nr,nc) not in visited: 
                        visited.add((nr,nc)) 
                        queue.append((nr,nc))
        
        checked = set()
        for i in range(rows): 
            for j in range(cols):   
                bfs(i,j)  
                checked.add((i,j))
        
        return max(dp.values())