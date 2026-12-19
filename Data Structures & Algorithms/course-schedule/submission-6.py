class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        neighbor = defaultdict(list)
        indegree = [0] * numCourses  
        
        for src,des in prerequisites: 
            indegree[des] += 1 
            neighbor[src].append(des) 

        queue = deque() 

        for n in range(numCourses): 
            if indegree[n] == 0: 
                queue.append(n) 
        
        idx = 0 
        while queue:
            node = queue.popleft()
            idx += 1 
            for nei in neighbor[node]: 
                indegree[nei] -= 1 
                if indegree[nei] == 0: 
                    queue.append(nei) 
        
        return idx == numCourses 