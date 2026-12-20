class DSU: 
    def __init__(self,n): 
        self.parent = [ i for i in range(n) ] 
        self.rank = [1] * n 
    
    def find(self,x): 
        if self.parent[x] != x: 
            self.parent[x] = self.find(self.parent[x])  

        return self.parent[x]  
    
    def union(self,x,y): 
        rootX = self.parent[x] 
        rootY = self.parent[y] 

        if rootX == rootY: return False 
        if self.rank[rootX] < self.rank[rootY]: 
            self.parent[rootX] = rootY 
            self.rank[rootY] += 1 
        elif self.rank[rootY] < self.rank[rootX]: 
            self.parent[rootY] = rootX 
            self.rank[rootX] += 1 
        
        else: 
            self.parent[rootY] = rootX 
            self.rank[rootX] += 1 
        
        return True 
class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int: 
        n = len(points)
        edges = [] 

        for i in range(len(points)):  
            x1,y1 = points[i]
            for j in range(i,len(points)): 
                x2,y2 = points[j] 
                dist = abs(x1-x2) + abs(y1-y2) 
                edges.append((i,j,dist)) 
        
        edges.sort(key = lambda x:x[2]) 
        dsu = DSU(n) 

        total = 0 
        for e1,e2,dist in edges: 
            if dsu.union(e1,e2): 
                total += dist 
        
        return total 