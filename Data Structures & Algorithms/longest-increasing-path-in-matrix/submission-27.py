class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int: 
        directions = [
            (1,0),(-1,0),(0,1),(0,-1)
        ]
        adj = defaultdict(set)  
        indegree = defaultdict(int) 

        rows = len(matrix) 
        cols = len(matrix[0]) 
        # dp[(i,j)] = Longest Increasing Path starting at ceil (i,j)
        dp = defaultdict(int)
        queue = deque()

        for i in range(rows): 
            for j in range(cols):
                cr,cc = i,j
                dp[(cr,cc)] = 1 

                for dr,dc in directions:  
                    nr,nc = cr + dr,cc + dc
                    if (
                        nr < 0 or 
                        nc < 0 or 
                        nr >= rows or 
                        nc >= cols or 
                        matrix[cr][cc] <= matrix[nr][nc] 
                    ): continue 
                    adj[(cr,cc)].add((nr,nc)) 
                    indegree[(nr,nc)] += 1  

  
        for node in adj.keys(): 
            if indegree[node] == 0: queue.append(node)  
        
        print(dp)
        while queue: 
            node = queue.popleft() 
            for nei in adj[node]: 
                indegree[nei] -= 1 
                dp[nei] = max(dp[nei], 1 + dp[node])

                if indegree[nei] == 0: 
                    queue.append(nei) 
        
        return max(dp.values()) 


