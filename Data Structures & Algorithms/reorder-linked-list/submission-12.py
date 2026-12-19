# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow,fast = head,head.next 

        while fast and fast.next: 
            slow = slow.next
            fast = fast.next.next 
        
        curr = slow.next 
        slow.next = None 
        prev = None 

        while curr: 
            nxt = curr.next 
            curr.next = prev
            prev = curr 
            curr = nxt 
        # 1  2  3         6   5   4 
        # h1 n1           h2  n2    
        head1 = head 
        head2 = prev    
        while head2: 
            next1 = head1.next 
            next2 = head2.next 
            head2.next = next1 
            head1.next = head2

            head1 = next1 
            head2 = next2 
        
        return 




