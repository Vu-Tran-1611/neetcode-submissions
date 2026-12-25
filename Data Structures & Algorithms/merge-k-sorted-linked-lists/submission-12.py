# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Wrapper: 
    def __init__(self,node): 
        self.node = node
    def __lt__(self,other): 
        return self.node.val < other.node.val

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        minHeap = [] 

        for head in lists: 
            while head: 
                wrapper = Wrapper(head) 
                heapq.heappush(minHeap,wrapper)
                head = head.next 
        
        dummy = curr = ListNode()  
        while minHeap:  
            wrapper = heapq.heappop(minHeap) 
            curr.next = wrapper.node
            curr = curr.next
        return dummy.next

                