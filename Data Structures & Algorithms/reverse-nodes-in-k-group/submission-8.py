# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = earlyNode = ListNode(next = head) 

        def getLastNodeInGroup(node,k): 
            while node and k > 0: 
                node = node.next 
                k -= 1 
            return node 
        
        while True:  
            lastNodeInGroup = getLastNodeInGroup(earlyNode,k)  
            if not lastNodeInGroup: 
                break 
            nxtGroup = lastNodeInGroup.next 
            prev,curr = nxtGroup,earlyNode.next 
            while curr != nxtGroup: 
                nxt = curr.next
                curr.next = prev 
                prev = curr 
                curr = nxt 
            
            tmp = earlyNode.next 
            earlyNode.next = lastNodeInGroup 
            earlyNode = tmp 

        return dummy.next 
            