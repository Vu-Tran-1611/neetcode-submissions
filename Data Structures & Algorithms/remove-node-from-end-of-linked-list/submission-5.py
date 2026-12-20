# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        hmap = {} 
        count = 0 
        dump = head 
        
        while dump: 
            hmap[count] =dump 
            count += 1 
            dump = dump.next 
        
        delPos = len(hmap) - n 
        prev = hmap.get(hmap[delPos-1],None) 
        nxt = hmap.get(hmap[delPos+1],None) 

        hmap[delPos] = None 
        if prev: 
            prev.next = nxt 
            return head 
        return nxt 