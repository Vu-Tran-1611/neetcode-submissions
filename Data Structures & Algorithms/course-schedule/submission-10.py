class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = defaultdict(set) 
        indegree = [0] * numCourses

        for course,preq in prerequisites: 
            adj[preq].add(course) 
            indegree[course] += 1 
        
        queue = deque() 

        for course in range(numCourses): 
            if indegree[course] == 0: 
                queue.append(course) 
        
        cnt = 0 
        while queue: 
            node = queue.popleft()  
            cnt += 1 
            for nei in adj[node]: 
                indegree[nei] -= 1 
                if indegree[nei] == 0: 
                    queue.append(nei) 
        
        return True if cnt == numCourses else False 