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
         
        first = head 
        prev,half = None,slow.next 
        slow.next = None
        while half: 
            nxt = half.next 
            half.next = prev 
            prev = half 
            half = nxt 
        second = prev 

        while  second: 
            nxtFirst,nxtSecond = first.next,second.next 
            first.next = second  
            second.next = nxtFirst 
            first = nxtFirst   
            second = nxtSecond  
        return 
