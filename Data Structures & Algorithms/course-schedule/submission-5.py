class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        indegree = [0] * numCourses
        adj = [[] for i in range(numCourses)] 

        for src,des in prerequisites: 
            indegree[des] += 1 
            adj[src].append(des) 
        
        queue = deque() 
        for n in range(numCourses): 
            if indegree[n] == 0: queue.append(n) 
        
        index = 0 

        while queue: 
            node = queue.popleft() 
            index += 1 
            for nei in adj[node]: 
                indegree[nei] -= 1 
                if indegree[nei] == 0: 
                    queue.append(nei) 
        
        if index != numCourses: return False 
        return True 
