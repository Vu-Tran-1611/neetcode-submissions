# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        mp = {} 
        dump = head
        cnt = 0 
        while dump: 
            mp[cnt] = dump 
            cnt += 1
            dump = dump.next 
        
        curr = mp.get(cnt-n)
        prev = mp.get(cnt-n-1,None)  
        nxt = mp.get(cnt-n+1,None)
        if prev: 
            prev.next = nxt 
            return head 
        else: 
            return nxt 

