class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adj = defaultdict(set) 
        indegree = [0] * numCourses 

        for crs,preq in prerequisites: 
            adj[preq].add(crs) 
            indegree[crs] += 1 
        
        queue = deque()

        for crs in range(numCourses): 
            if indegree[crs] == 0: 
                queue.append(crs) 
        
        out = []
        while queue: 
            node = queue.popleft() 
            out.append(node) 
            for nei in adj[node]: 
                indegree[nei] -= 1
                if indegree[nei] == 0: 
                    queue.append(nei) 
        
        if len(out) == numCourses: 
            return out 
        return []
