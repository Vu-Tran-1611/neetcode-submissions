class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = [[] for _ in range(numCourses)] 
        indegree = [0] * numCourses  
        # [0,1] , [1,2] 

        # 1 -> 0 
        # 2 -> 1 

        for course,pre in prerequisites: 
            adj[pre].append(course) 
            indegree[course] += 1 

        queue = deque() 
        for node,deg in enumerate(indegree): 
            if deg == 0: 
                queue.append(node) 
        
        k = 0 

        while queue: 
            node = queue.popleft() 
            k += 1 
            for nei in adj[node]: 
                indegree[nei] -= 1 
                if indegree[nei] == 0: 
                    queue.append(nei) 

        return k == numCourses  
