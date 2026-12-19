# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow, fast = head,head.next 

        while fast and fast.next: 
            slow = slow.next 
            fast = fast.next.next 
        
        second = slow.next 
        slow.next = None 
        prev = None 

        while second: 
            t = second.next 
            second.next = prev 
            prev = second 
            second = t 
        
        f,s = head,prev 

        while s: 
            fn = f.next 
            sn = s.next 

            f.next = s 
            s.next = fn 

            f,s = fn,sn 
        
        return 
