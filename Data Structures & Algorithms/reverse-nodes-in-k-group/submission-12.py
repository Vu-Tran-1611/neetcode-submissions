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
            last = getLast(early,k)
            if not last: break  
            nxtGroup = last.next 
            prev,curr = nxtGroup, early.next  

            while curr != nxtGroup: 
                nxt = curr.next 
                curr.next = prev 
                prev = curr 
                curr = nxt 
            
            tmp = early.next 
            early.next = last 
            early = tmp

        return dummy.next 