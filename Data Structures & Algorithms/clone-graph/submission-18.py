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
        root = Node(node.val)
        stack = [node] 
        mp = {node:root}
        while stack: 

            curr = stack.pop() 
            for nei in curr.neighbors: 
                if nei not in mp: 
                    newNode = Node(nei.val) 
                    mp[nei] = newNode
                    stack.append(nei) 
                mp[curr].neighbors.append(mp[nei]) 
        
        return mp[node]