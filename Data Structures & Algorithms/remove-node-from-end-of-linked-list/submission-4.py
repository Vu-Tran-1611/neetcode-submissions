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
            count += 1 
            dump = dump.next
        
        delpos  = len(hmap) - n 
        prev = hmap.get(delpos-1,None) 
        nxt = hmap.get(delpos+1,None) 
        hmap[delpos] = None 

        if prev: 
            prev.next = nxt 
            return head 
        return nxt 
