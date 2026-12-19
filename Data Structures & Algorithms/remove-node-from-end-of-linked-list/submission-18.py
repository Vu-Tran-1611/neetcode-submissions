# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        cnt = 0 
        curr = head  
        mp = {}
        while curr: 
            mp[cnt] = curr
            cnt +=1 
            curr = curr.next 
        
        idx = len(mp) - n  
        node = mp[idx] 
        prev = mp.get(idx-1,None) 
        nxt = mp.get(idx+1,None) 

        if prev: 
            prev.next = node.next
            return head 
        else: 
            return node.next 

        
