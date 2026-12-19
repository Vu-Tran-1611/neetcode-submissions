class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = defaultdict(set)
        indegree = defaultdict(int)
        for crs,preq in prerequisites: 
            adj[preq].add(crs) 
            indegree[crs] += 1 
        
        queue = deque() 
        for i in range(numCourses): 
            if indegree[i] == 0: 
                queue.append(i) 
        
        cnt = 0 
        while queue: 
            node = queue.popleft() 
            cnt += 1 

            for nei in adj[node]: 
                indegree[nei] -= 1 
                if indegree[nei] == 0: 
                    queue.append(nei) 
        
        return cnt == numCourses

