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
        elif self.rank[rootA] > self.rank[rootB]: 
            self.parent[rootB] = rootA 
        else:
            self.parent[rootA] = rootB 
            self.rank[rootB] += 1 
        
        return True 
        

class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) != n-1: return False 
        
        unionFind = DSU(n) 

        for e1,e2 in edges: 
            if not unionFind.union(e1,e2): return False 
        
        return True 
        