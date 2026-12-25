# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        cnt = 0 
        tmp = head 
        mp = {} # {idx: node }
        while tmp:  
            mp[cnt] = tmp
            cnt += 1  
            tmp = tmp.next 
        
        delPos = cnt - n  
        if delPos == 0: 
            head = head.next 
        else: 
            prevNode = mp[delPos-1] 
            nxtNode = mp[delPos].next 
            prevNode.next = nxtNode 
        
        return head 