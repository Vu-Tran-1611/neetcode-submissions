# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        queue1 = deque([p]) 
        queue2 = deque([q]) 

        list1 = [] 
        list2 = [] 
        while queue1 and queue2: 
            node1 = queue1.popleft() 
            node2 = queue2.popleft()  

            list1.append(node1.val if node1 else None)
            list2.append(node2.val if node2 else None)

            if node1: 
                queue1.append(node1.left)
                queue1.append(node1.right)
            
            if node2: 
                queue2.append(node2.left)
                queue2.append(node2.right) 
         
        if queue1 or queue2: return False 
        return list1 == list2