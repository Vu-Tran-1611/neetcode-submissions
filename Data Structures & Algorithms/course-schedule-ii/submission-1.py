class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        mp = defaultdict(list) 
        for crs, pre in prerequisites: 
            mp[crs].append(pre) 
        processed = set()  
        visiting = set()
        queue = deque()
        def dfs(crs): 
            if crs in visiting: return False 
            if crs in processed: 
                return True 
            visiting.add(crs) 

            for pre in mp[crs]: 
                if not dfs(pre): return False 
            queue.append(crs)
            visiting.remove(crs)  
            processed.add(crs)
            return True 
        

        for crs in range(numCourses): 
            if not dfs(crs): return [] 
        
        return list(queue)