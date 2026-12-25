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
        mp = {None:None}  # Original: Copy 
        tmp = head 

        while tmp: 
            node = Node(tmp.val) 
            mp[tmp] = node 
            tmp = tmp.next  
        
        tmp = head 
        while tmp: 
            nxt = tmp.next 
            random = tmp.random 

            mp[tmp].next = mp[nxt] 
            mp[tmp].random = mp[random]

            tmp = tmp.next  
        
        return mp[head]