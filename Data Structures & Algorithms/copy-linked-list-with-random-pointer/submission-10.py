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
        curr = head 
        mp = {None:None} 
        while curr:  
            node = Node(curr.val) 
            mp[curr] = node 
            curr = curr.next 
        
        curr = head 
        while curr: 
            mp[curr].next = mp[curr.next]
            mp[curr].random = mp[curr.random]
            curr = curr.next 
        
        return mp[head] 


