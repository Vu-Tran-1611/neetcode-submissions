class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adj = [[] for _ in range(numCourses)] 
        indegree = [0] * numCourses  

        for cour,pre in prerequisites:   
            adj[pre].append(cour) 
            indegree[cour] += 1 
        
        queue = deque() 

        for n,deg in enumerate(indegree): 
            if deg == 0: 
                queue.append(n) 
        
        res = [] 

        while queue: 
            node = queue.popleft() 
            res.append(node) 
            for nei in adj[node]: 
                indegree[nei] -= 1 
                if indegree[nei] == 0: 
                    queue.append(nei) 
        
        if len(res) != len(indegree): 
            return [] 
        
        return res 


