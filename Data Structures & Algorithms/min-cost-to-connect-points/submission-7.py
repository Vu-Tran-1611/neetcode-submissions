class DSU: 
    def __init__(self,n): 
        self.parent = [i for i in range(n)] 
        self.rank = [0] * n  

    def find(self,x): 
        if x != self.parent[x]: 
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
        dist = [] 
        dsu = DSU(n)

        for i in range(n):  
            x1,y1 = points[i]
            for j in range(i+1,n): 
                x2,y2 = points[j] 
                dist.append(( i,j,
                    abs(x1-x2) + abs(y1-y2)
                )) 
        
        dist.sort( key = lambda x:x[2] )
        out = 0 
        for src,tar,wei in dist: 
            if dsu.union(src,tar): out += wei 
        
        return out 

        