# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]: 
        def getKth(node,k): 
            while node and k > 0: 
                node = node.next 
                k -= 1 
            return node 
        
        dump = earlyNode = ListNode(0,next = head) 
        while True: 
            kth = getKth(earlyNode,k) 
            if not kth: break  
            nextGroup = kth.next 
            prev,curr = nextGroup, earlyNode.next 
            while curr != nextGroup:  
                tmp = curr.next 
                curr.next = prev 
                prev = curr 
                curr = tmp 

            tmp = earlyNode.next  
            earlyNode.next = kth
            earlyNode = tmp 

        return dump.next 
