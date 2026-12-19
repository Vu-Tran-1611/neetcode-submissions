class DSU: 
    def __init__(self,n): 
        self.parent = [i for i in range(n)]
        self.rank = [0] * n 
    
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
        dsu = DSU(n) 
        edges = []

        for i in range(len(points)): 
            xi,yi = points[i]
            for j in range(i+1,len(points)):  
                xj,yj = points[j]
                edges.append( (i,j,abs(xi-xj) + abs(yi-yj)) ) 
        
        edges.sort(key = lambda x:x[2]) 
        cost = 0 
        for e1,e2,d in edges: 
            if dsu.union(e1,e2): 
                cost += d 
        
        return cost 


        