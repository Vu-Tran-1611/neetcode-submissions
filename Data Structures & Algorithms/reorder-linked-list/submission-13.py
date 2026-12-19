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
        
        second = slow.next 
        slow.next = None 
        prev = None 

        while second: 
            nxt = second.next 
            second.next = prev 
            prev = second 
            second = nxt 
        
        first, second = head,prev 

        while second: 
            fn,sn = first.next,second.next 
            second.next = fn 
            first.next = second 

            first = fn 
            second = sn 

        return 

        # 2     4   6     10    8 
        # f     fn  f      s     sn 

        # 2 -> 10 -> 4 



