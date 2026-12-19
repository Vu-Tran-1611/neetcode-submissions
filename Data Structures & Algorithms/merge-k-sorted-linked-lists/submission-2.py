# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class NodeWrapper: 
    def __init__(self,node):
        self.node = node
    def __lt__(self,other): 
        return self.node.val < other.node.val
class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists: return None 
        minHeap = [] 
        for head in lists: 
            if head: 
                heapq.heappush(minHeap,NodeWrapper(head)) 
        
        dump = curr = ListNode(0)
        while minHeap:  
            wrapper = heapq.heappop(minHeap) 
            node = wrapper.node 
            curr.next = node 
            curr = curr.next

            if node.next: 
                heapq.heappush(minHeap,NodeWrapper(node.next)) 
        
        return dump.next 





