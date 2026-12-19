# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        def getGRLastNode(node,k): 
            while node and k > 0: 
                k -= 1 
                node = node.next 
            return node 
        
        dummy = early = ListNode(next = head) 
        while True: 
            grLastNode = getGRLastNode(early,k) 
            if not grLastNode: break  
            nxtGroup = grLastNode.next
            prev,curr = nxtGroup,early.next   

            while curr != nxtGroup: 
                nxt = curr.next 
                curr.next = prev 
                prev = curr 
                curr = nxt 
            
            tmp = early.next 
            early.next = grLastNode 
            early = tmp 

        return dummy.next