# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        def getLastInGr(node,k):
            while node and k > 0: 
                node = node.next 
                k -= 1 
            return node 
        
        dummy = earlyNode = ListNode(0,head) 
        while True:  
            lastNode = getLastInGr(earlyNode,k)    
            if not lastNode: break 
            nxtGroup = lastNode.next
            prev,curr =   nxtGroup,earlyNode.next
            while curr !=   nxtGroup: 
                tmp = curr.next 
                curr.next = prev 
                prev = curr 
                curr = tmp 
            
            tmp = earlyNode.next 
            earlyNode.next = lastNode  
            earlyNode = tmp 
        
        return dummy.next 


