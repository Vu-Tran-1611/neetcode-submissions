class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        adj = defaultdict(set)  
        indegree = {} 

        for w in words: 
            for c in w: 
                indegree[c] = 0 
        
        for i in range(len(words)-1): 
            w1 = words[i] 
            w2 = words[i+1] 
            minLen = min(len(w1),len(w2)) 
            if w1[:minLen] == w2[:minLen] and len(w1) > len(w2): 
                return "" 
            
            for j in range(minLen): 
                if w1[j] != w2[j]: 
                    if w2[j] not in adj[w1[j]]: 
                        adj[w1[j]].add(w2[j]) 
                        indegree[w2[j]] += 1 
                    break 
        
        queue = deque() 
        for node, deg in indegree.items():
            if deg == 0: 
                queue.append(node) 

        out = []
        while queue:  
            node = queue.popleft() 
            out.append(node)

            for nei in adj[node]: 
                indegree[nei] -= 1 
                if indegree[nei] == 0: 
                    queue.append(nei) 
                    
    
        if len(out) == len(indegree): 
            return "".join(out) 
        return "a"






