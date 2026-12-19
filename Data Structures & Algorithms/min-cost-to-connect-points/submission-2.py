class DSU: 
    def __init__(self,n): 
        self.parent = list(range(n)) 
        self.rank = [0] * n 
    def find(self,x): 
        if self.parent[x] != x: 
            self.parent[x] = self.find(self.parent[x]) 
        return self.parent[x] 
    def union(self,x,y): 
        rootX = self.find(x) 
        rootY = self.find(y) 
        if rootX == rootY: return False 
        elif self.rank[rootX] < self.rank[rootY]: 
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
        edges = []  
        for i in range(n):  
            x1,y1 = points[i]
            for j in range(i+1,n): 
                x2,y2 = points[j] 
                dis = abs(x1-x2) + abs(y1-y2) 
                edges.append((i,j,dis)) 
        
        edges.sort(key = lambda x: x[2])

        unionFind = DSU(n) 
        used = 0 
        cost = 0 

        for e1,e2,w in edges: 
            if unionFind.union(e1,e2): 
                used += 1 
                cost += w 
            if used == n-1: break 
        
        return cost 


        
        