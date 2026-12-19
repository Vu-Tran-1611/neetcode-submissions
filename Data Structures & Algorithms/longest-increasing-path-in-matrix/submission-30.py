class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        rows = len(matrix) 
        cols = len(matrix[0]) 
        adj = defaultdict(set)   
        indegree = {}
        for r in range(rows): 
            for c in range(cols):   
                indegree[(r,c)] = 0
        directions = [
            (0,1),
            (0,-1), 
            (1,0),
            (-1,0) 
        ]
        
        for r in range(rows): 
            for c in range(cols):  
                for dr,dc in directions: 
                    nr,nc = r + dr, c + dc 
                    if (
                        nr < 0 or 
                        nc < 0 or 
                        nr >= rows or 
                        nc >= cols or 
                        matrix[r][c] <= matrix[nr][nc]
                    ): continue 
                    adj[(r,c)].add((nr,nc))   
                    indegree[(nr,nc)] += 1  
        
        queue = deque() 
        for node,ind in indegree.items(): 
            if ind == 0: 
                queue.append((node,1))

        bestPath = 0
        while queue: 
            node,length = queue.popleft() 
            bestPath = max(bestPath,length) 

            for nei in adj[node]: 
                indegree[nei] -= 1 
                if indegree[nei] == 0: 
                    queue.append((nei,length + 1))
        
        return bestPath 

        
      