class DSU: 
    def __init__(self,n): 
        self.rank = [0] * n 
        self.parent = [i for i in range(n)] 
    
    def find(self,x): 
        if self.parent[x] != x: 
            self.parent[x] = self.find(self.parent[x]) 
        
        return self.parent[x] 
    
    def union(self,x,y): 
        rootX = self.find(x) 
        rootY = self.find(y) 

        if rootX == rootY: return False 

        if self.rank[rootX] < self.rank[rootY]: 
            self.parent[rootX] = rootY  

        elif self.rank[rootY] < self.rank[rootX]: 
            self.parent[rootY] = rootX 
        
        else: 
            self.parent[rootY] = rootX 
            self.rank[rootX] += 1 
        
        return True 


class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int: 
        n = len(points) 
        edges = list() 

        for i in range(n): 
            x1,y1 = points[i]
            for j in range(i+1,n): 
                x2,y2 = points[j] 
                dist = abs(x2-x1) + abs(y2-y1) 
                edges.append( [i,j,dist] )

        edges.sort(key = lambda x:x[2]) 

        dsu = DSU(n) 
        total = 0 
        for v1,v2,w in edges: 
            if dsu.union(v1,v2): 
                total += w 
        
        return total
