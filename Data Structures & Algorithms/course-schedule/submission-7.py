class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = [[] for _ in range(numCourses)] 
        indegree = [0] * numCourses 

        for s,t in prerequisites: 
            adj[s].append(t) 
            indegree[t] += 1 
        
        queue = deque() 
        for i,n in enumerate(indegree): 
            if n == 0: 
                queue.append(i) 
        
        k = 0
        while queue: 
            curr = queue.popleft() 
            k += 1 
            for nei in adj[curr]: 
                indegree[nei] -= 1 

                if indegree[nei] == 0: 
                    queue.append(nei)  
        
        return k == numCourses 
