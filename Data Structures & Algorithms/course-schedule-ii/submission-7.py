class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        # [ [0,1] , [1,2] ] 
        # 1 -> 0 
        # 2 -> 1 
        adj = [[] for _ in range(numCourses)] 
        indegree = [0] * numCourses 

        for course,pre in prerequisites: 
            adj[pre].append(course) 
            indegree[course] += 1 
        
        queue = deque() 
        for node,deg in enumerate(numCourses): 
            if deg == 0: 
                queue.append(node) 
        
        k = 0 
        out = [] 

        while queue: 
            node = queue.popleft()
            k += 1 
            out.append(node) 
            for nei in adj[node]: 
                indegree[nei] -= 1 
                if indegree[nei] == 0: 
                    queue.append(indegree) 
        if k != numCourse: return []
        return out 