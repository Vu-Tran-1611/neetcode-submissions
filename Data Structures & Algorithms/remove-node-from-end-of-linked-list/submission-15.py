# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        mp = defaultdict(None)
        count = 0 
        dump = head 
        while dump: 
            mp[count] = dump 
            count += 1 
            dump = dump.next 
        
        delPos = count - n
        if mp.get(delPos-1): 
            mp.get(delPos-1).next = mp.get(delPos+1)
            return head 
        
        return mp.get(delPos+1) 
    

        