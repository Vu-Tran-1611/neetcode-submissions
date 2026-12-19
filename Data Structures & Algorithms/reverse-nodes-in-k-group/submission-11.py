# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        def getLast(node,k): 
            while node and k: 
                node = node.next 
                k -= 1 
            
            return node  

        dummy = early = ListNode(next = head) 

        while True: 
            lastNode = getLast(early,k) 
            if not lastNode: break 
            nxtGroup = lastNode.next 
            prev,curr = nxtGroup,early.next 
            
            while curr != nxtGroup: 
                nxt = curr.next 
                curr.next = prev 
                prev = curr 
                curr = nxt 
            
            tmp = early.next 
            early.next = lastNode 
            early = tmp 
        
        return dummy.next 


