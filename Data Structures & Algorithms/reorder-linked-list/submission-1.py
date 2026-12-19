# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        stack = []
        temp = head 
        while temp: 
            stack.append(temp) 
            temp = temp.next 
        
        temp = head
     
        for _ in range(len(stack) // 2): 
            top = stack.pop()
            top.next = temp.next 
            temp.next = top 
            temp = top.next 
        temp.next = None 

        return  
