# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        mp = {} 
        cnt = 0  
        temp = head 
        while temp: 
            mp[cnt] = temp 
            cnt += 1 
            temp = temp.next 
        
        deletedPos = len(mp) - n 
        prev = mp.get(deletedPos-1,None) 
        nxt = mp.get(deletedPos+1,None) 
        if prev: 
            prev.next = nxt 
            return head 
        return nxt 
        

