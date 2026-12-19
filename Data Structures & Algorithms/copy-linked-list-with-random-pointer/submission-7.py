"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        mp = {None:None} 
        node = head 
        while node: 
            mp[node] = Node(x = node.val) 
            node = node.next 
        
        node = head 
        while node: 
            current = mp[node] 
            current.next = mp[node.next] 
            current.random = mp[node.random] 
            node = node.next 
        
        return mp[head]