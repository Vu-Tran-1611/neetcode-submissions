# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        h1 = l1 
        h2 = l2 
        pre = None 
        while h1: 
            h2.val = h2.val + h1.val 
            remainder = int(h2.val>9)
            h2.val = h2.val % 10  
            
            if not h2.next: 
                dump = ListNode() 
                h2.next = dump 

            h2.next.val += remainder 
            pre = h2 
            h2 = h2.next 
            h1 = h1.next 
        
        if pre.next.val == 0:  pre.next = None 
        return l2