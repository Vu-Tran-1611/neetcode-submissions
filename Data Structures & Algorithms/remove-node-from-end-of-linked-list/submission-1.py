# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dump = head 
        hmap = {}
        count = 0
        while dump: 
            hmap[count] = dump 
            dump = dump.next 
            count+=1 
        
        delPos = count-n 
        prev = hmap.get(delPos-1 ,None)
        nxt = hmap.get(delPos+1,None) 
        del hmap[delPos] 
        if prev: 
            prev.next = nxt 
            return head 
        return None 

        
