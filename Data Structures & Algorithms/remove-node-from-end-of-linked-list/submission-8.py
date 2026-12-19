# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        mp = {None:None} 
        count = 0
        node = head
        while node: 
            mp[count] = node 
            count += 1 
            node = node.next 
        
        delPos = count - n  
        prev = mp.get(delPos-1,None)
        nxt = mp.get(delPos+1,None)

        if prev: 
            prev.next = nxt 
            return head 
        else: return nxt 
