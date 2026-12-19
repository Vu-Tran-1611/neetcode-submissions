class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        indegree = [0] * numCourses 
        adj = [[] for i in range(numCourses)] 

        for src,des in prerequisites: 
            adj[src].append(des) 
            indegree[des] += 1 
        
        queue = deque() 
        
        for n in range(numCourses): 
            if indegree[n] == 0: 
                queue.append(n) 
        
        index = 0 
        out = [] 

        while queue: 
            node = queue.popleft() 
            out.append(node)
            index += 1 
            
            for nei in adj[node]: 
                indegree[nei] -= 1 
                if indegree[nei] == 0: queue.append(nei) 
        
        if index != numCourses: return [] 
        else: return out[::-1]

