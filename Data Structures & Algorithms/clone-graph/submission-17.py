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
        dump = node 
        mp = {dump:Node(node.val)} 
        stack = [node] 

        while stack: 
            curr = stack.pop()
            for nei in curr.neighbors: 
                if nei not in mp: 
                    stack.append(nei) 
                    mp[nei] = Node(nei.val) 
                mp[curr].neighbors.append(mp[nei]) 
        return mp[node]