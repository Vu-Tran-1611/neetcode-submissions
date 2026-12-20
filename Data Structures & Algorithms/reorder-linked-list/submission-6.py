# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow, fast = head, head.next 

        while fast and fast.next: 
            slow = slow.next 
            fast = fast.next.next 
        
        slow.next = None 
        second = slow.next 
        prev = None 
        while second: 
            t = second.next 
            second.next = prev 
            prev = second
            second = t  
        
        first, second = head, prev 

        while second: 
            fn = first.next
            sn = second.next 

            first.next = second 
            second.next = fn 

            first, second = fn, sn 
        
        return 
