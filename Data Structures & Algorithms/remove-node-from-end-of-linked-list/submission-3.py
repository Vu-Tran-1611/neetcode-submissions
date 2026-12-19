# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        count,dump = 0,head 
        while dump: 
            count += 1 
            dump = dump.next 
        
        delPos = count - n   

        count,curr,prev = 0,head,None
        while curr: 
            if count == delPos: 
                if prev: 
                    prev.next = prev.next.next 
                else: head = curr.next    
                return head
            count += 1 
            prev = curr
            curr = curr.next 
        
        return head


