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
        dump = head 
        mp = {None:None}
        while dump: 
            node = Node(dump.val) 
            mp[dump] = node 
            dump=dump.next
        
        dump = head 
        while dump: 
            node = mp[dump] 
            node.next = mp[dump.next]
            node.random = mp[dump.random]  
            dump = dump.next
        return mp[head]