# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        
        def getLast(node,k): 
            while node and k > 0: 
                node = node.next 
                k -= 1 
            return node 

        res = prevInGroup = ListNode(0,head) 

        while True: 
            lastInGroup = getLast(prevInGroup,k) 
            if not lastInGroup: break 
            nextGroup = lastInGroup.next
            prev,curr = lastInGroup.next, prevInGroup.next 
            while curr != nextGroup: 
                nxt = curr.next 
                curr.next = prev 
                prev = curr 
                curr = nxt 

            tmp = prevInGroup.next 
            prevInGroup.next = lastInGroup 
            prevInGroup = tmp 

        return res.next 