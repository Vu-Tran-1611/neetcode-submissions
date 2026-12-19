class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adj = [[] for _ in range(numCourses)] 
        indegree = [0] * numCourses 
        # [1,0] , [2,1]
        # 0 -> 1   
        # 1 -> 2  
        # 0 -> 1 -> 2 
        # 0 -> 1 -> 2  

        for cr,pre in prerequisites: 
            adj[pre].append(cr)  
            indegree[cr] += 1  
        
        queue = deque()
        for node,deg in enumerate(indegree): 
            if deg == 0: 
                queue.append(node) 
        
        idx = 0 
        out = [] 
        while queue: 
            node = queue.popleft()  
            idx += 1 
            out.append(node)
            for nei in adj[node]: 
                indegree[nei] -= 1 
                if indegree[nei] == 0: 
                    queue.append(nei) 
            
        if idx != numCourses: return [] 
        return out 
