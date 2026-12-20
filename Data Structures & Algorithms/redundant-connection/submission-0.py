class DSU:
    def __init__(self,n): 
        self.parent = list(range(1,n+1)) 
        self.rank = [0] * (n+1)
    
    def find(self,x): 
        print(self.parent[x])
        if self.parent[x] != x: 
            self.parent[x] = self.find(self.parent[x]) 
        return self.parent[x] 

    def union(self,a,b): 
        rootA = self.find(a) 
        rootB = self.find(b) 
        if rootA == rootB: return False 
        elif self.rank[rootA] < self.rank[rootB]: 
            self.parent[rootA] = rootB 
        elif self.rank[rootB] < self.rank[rootA]: 
            self.parent[rootB] = rootA  
        else: 
            self.parent[rootB] = rootA 
            self.rank[rootA] += 1 
        return True 
class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges)
    
        unionFind = DSU(n)  
        for e1,e2 in edges: 
            if not unionFind.union(e1,e2): 
                return [e1,e2] 
        

