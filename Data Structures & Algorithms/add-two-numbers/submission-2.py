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
        dump = 0 
        while h1 or dump: 
            if not h1: h1 = ListNode()

            h2.val = h2.val + h1.val + dump
            h2.val = h2.val % 10  
            
            remainder = int(h2.val>9)
            dump = remainder 

            if not h2.next: 
                h2.next = ListNode() 
                
            pre = h2 
            h2 = h2.next 
            h1 = h1.next 
        
        if pre.next.val == 0:  pre.next = None 
        return l2