"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']: 
        if not node: return None
        originalNode = node
        mp = {node : Node(node.val)}
        def dfs(start): 
            visited = set() 
            stack = [start] 
            while stack: 
                curr = stack.pop() 
                if curr in visited: continue 
                visited.add(curr) 
                for neigh in curr.neighbors:
                    if neigh not in mp:
                        mp[neigh] = Node(neigh.val)
                        stack.append(neigh)
                    mp[curr].neighbors.append(mp[neigh]) 
        
                    # if neigh not in visited:  
                        
        dfs(node)
        return mp[originalNode]
