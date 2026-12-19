class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        mp = defaultdict(list) 
        for crs, pre in prerequisites: 
            mp[crs].append(pre) 
        visited = set() 
        queue = deque()
        def dfs(crs): 
            if crs in visited: return False 
            if mp[crs] == []: 
                queue.appendleft(crs)
                return True 
            visited.add(crs) 

            for pre in mp[crs]: 
                if not dfs(pre): return False 
            queue.append(crs)
            visited.remove(crs) 
            mp[crs] = []
            return True 
        

        for crs in range(numCourses): 
            if not dfs(crs): return [] 
        
        return list(queue)