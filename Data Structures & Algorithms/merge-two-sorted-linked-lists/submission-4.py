# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        curr1 = list1 
        curr2,next2 = list2, list2.next if list2 else None
        while curr1 and next2: 
            if curr1.val >= curr2.val and curr1.val < next2.val: 
                next1 = curr1.next 
                curr2.next = curr1 
                curr1.next = next2 

                curr2 = curr2.next 
                curr1 = next1 
            
            else: 
                next2 = next2.next 
                curr2 = curr2.next 
        if list2 and not next2 and curr1: 
            curr2.next = curr1 
        
        return list2 if list2 else list1

            
