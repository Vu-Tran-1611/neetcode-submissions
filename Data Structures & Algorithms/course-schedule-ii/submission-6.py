class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        neighbor = defaultdict(list) 
        indegree = [0] * numCourses 

        for src,des in prerequisites: 
            indegree[des] += 1 
            neighbor[src].append(des) 
        
        queue = deque() 
        for node in range(numCourses): 
            if indegree[node] == 0: 
                queue.append(node) 
        
        idx = 0  
        out = []
        while queue: 
            node = queue.popleft() 
            out.append(node)
            idx += 1 
            for nei in neighbor[node]: 
                indegree[nei] -= 1 
                if indegree[nei] == 0: queue.append(nei) 
        
        if idx != numCourses: return [] 
        else: return out[::-1] 
        