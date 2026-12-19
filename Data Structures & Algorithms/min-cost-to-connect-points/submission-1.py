class DSU: 
    def __init__(self,n): 
        self.parent = list(range(n)) 
        self.rank = [0] * n 
    def find(self,x): 
        if self.parent[x] != x: 
            self.parent[x] = self.find(self.parent[x]) 
        return self.parent[x] 

    def union(self,a,b): 
        rootA = self.find(a) 
        rootB = self.find(b) 

        if rootA == rootB: return False 
        if self.rank[rootA] < self.rank[rootB]: 
            self.parent[rootA] = rootB 
        elif self.rank[rootB] < self.rank[rootA]: 
            self.parent[rootB] = rootA 
        else: 
            self.parent[rootB] = rootA 
            self.rank[rootA] += 1 
        
        return True 
class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int: 
        n = len(points)
        edges = [] 
        for i in range(n): 
            x1,y1 = points[i]
            for j in range(i+1,n): 
                x2,y2 = points[j]
                w = abs(x1-x2) + abs(y1-y2) 
                if w !=0 :
                    edges.append((i,j,w)) 
# O(n* (n-1) /2 )  = O(edges) => O(n^2)
        dsu = DSU(n)
        edges.sort(key = lambda x: x[2])  # O(edges log edges ) = O(n^2 log n ) => TIme complexity 
        cost = 0 
        used = 0 
        for src,dst,w in edges: # O(n^2)
            if dsu.union(src,dst): # O(alpha(n)) = O(1)
                cost += w 
                used += 1 
            if used == n-1: break 
        
        return cost 


